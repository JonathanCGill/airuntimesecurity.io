"""MkDocs hook: surface the news page across the site.

docs/news.md is the only part of the site that changes every fortnight. Each
entry carries a verdict block:

    !!! success "Verdict: Prevented"
        **The controls would have prevented this.** One or two sentences.

        | Failure point | Control | Effect |
        |---|---|---|
        | ... | [Vaulted per-flow credential brokering](agent-identity.md#5-broker-credentials-instead-of-holding-them) | ... |

        **Not covered**: what the controls would not have caught.

        **Owned by**: the function that owns that gap.

Each control is a link to the section of the site that describes it. This hook
parses the entries once per build and uses them to:

- replace `<!-- NEWS_LATEST -->` on the home page with the newest entries,
- replace the scoreline, scoreboard, top-controls and limits markers on the
  news page,
- add a "Read next" panel to each news entry, built from the site pages the
  entry links to (threats first, then guides, then controls),
- write an Atom feed (`feed.xml`) with one entry per news item.

Nothing here edits files in docs/; everything is applied to the page markdown
at build time, so news.md stays the single source.
"""

from __future__ import annotations

import html
import logging
import re
from dataclasses import dataclass, field
from datetime import date, datetime, timezone
from pathlib import Path
from xml.sax.saxutils import escape as xml_escape

from markdown.extensions.toc import slugify

log = logging.getLogger("mkdocs.hooks.news")

NEWS_SRC = "news.md"
THREATS_SRC = "threat-modelling.md"

HEADING_RE = re.compile(r"^### (\d{4}-\d{2}-\d{2}): (.+?)\s*$")
TAGS_RE = re.compile(r"^\*\*Tags\*\*:\s*(.+)$")
VERDICT_RE = re.compile(r'^!!! (success|warning|danger) "(Verdict|Coverage): ([^"]+)"\s*$')

# Verdict type -> CSS modifier. The admonition type carries the meaning, the
# label is shown as written so the wording stays the author's.
VERDICT_CLASS = {"success": "good", "warning": "partial", "danger": "none"}

LINK_RE = re.compile(r"\[([^\]]+)\]\(([^)\s]+)\)")
H1_RE = re.compile(r"^# (.+?)\s*$", re.M)
FM_TITLE_RE = re.compile(r"\A---\n(?:.*\n)*?title:\s*(.+?)\s*\n(?:.*\n)*?---\n")

# Pages a "Read next" panel never points to: the owner is already named in the
# verdict, and the principles are linked from the top of the page.
NEXT_SKIP = {"traditional-controls.md#who-owns-what", "principles.md"}


@dataclass
class NewsItem:
    date: date
    title: str
    anchor: str
    tags: list[str] = field(default_factory=list)
    kind: str = ""          # "verdict" (incident) or "coverage" (research, guidance, launch)
    vtype: str = ""         # success | warning | danger
    label: str = ""         # Prevented, Contained, Not prevented, Covered, ...
    bottom_line: str = ""   # first paragraph of the verdict block, plain text
    summary: str = ""       # first paragraph after the tags, plain text
    controls: list[tuple[str, str]] = field(default_factory=list)  # (label, page#anchor) from the verdict table
    owned_by: str = ""      # who owns what the controls do not cover, plain text
    links: list[tuple[str, str]] = field(default_factory=list)  # (text, target) of internal links, in order


_items: list[NewsItem] = []
_page_titles: dict[str, str] = {}     # src_uri -> title, for pages news entries link to
_sections: dict[str, str] = {}        # "page.md#anchor" -> heading text
_docs_dir: Path | None = None


# ── parsing ────────────────────────────────────────────────────────────────

def _plain(md: str) -> str:
    """Strip the inline markdown used in news entries down to plain text."""
    text = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", md)
    text = re.sub(r"[*`]", "", text)
    return re.sub(r"\s+", " ", text).strip()


def heading_anchor(heading_text: str) -> str:
    """The id MkDocs' toc extension gives an h3 with this text."""
    return slugify(_plain(heading_text), "-")


def _finish_verdict(item: NewsItem, block: list[str]) -> None:
    """Pull the bottom line and the linked controls out of a verdict block's lines."""
    para: list[str] = []
    for line in block:
        if line.startswith("**Owned by**:"):
            item.owned_by = _plain(line.split(":", 1)[1])
            continue
        if line.startswith("|"):
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if len(cells) >= 2:
                for text, target in LINK_RE.findall(cells[1]):
                    if not target.startswith(("http", "#")) and target not in (t for _, t in item.controls):
                        item.controls.append((_plain(text), target))
        elif not item.bottom_line:
            if line.strip():
                para.append(line.strip())
            elif para:
                item.bottom_line = _plain(" ".join(para))
    if para and not item.bottom_line:
        item.bottom_line = _plain(" ".join(para))


def parse_news(text: str) -> list[NewsItem]:
    start = text.find("<!-- NEWS_START -->")
    end = text.find("<!-- NEWS_END -->")
    if start == -1 or end == -1:
        return []

    items: list[NewsItem] = []
    item: NewsItem | None = None
    block: list[str] | None = None   # lines of the current verdict block, dedented
    para: list[str] = []
    seen_tags = False

    def end_para():
        nonlocal para
        if item is not None and seen_tags and para and not item.summary:
            item.summary = _plain(" ".join(para))
        para = []

    def end_block():
        nonlocal block
        if item is not None and block is not None:
            _finish_verdict(item, block)
        block = None

    for line in text[start:end].splitlines():
        if block is not None:
            if line.startswith("    ") or not line.strip():
                block.append(line[4:])
                item.links += [(t, u) for t, u in LINK_RE.findall(line) if not u.startswith(("http", "#"))]
                continue
            end_block()

        m = HEADING_RE.match(line)
        if item is not None and not m:
            item.links += [(t, u) for t, u in LINK_RE.findall(line) if not u.startswith(("http", "#"))]
        if m:
            end_para()
            item = NewsItem(
                date=date.fromisoformat(m.group(1)),
                title=m.group(2),
                anchor=heading_anchor(f"{m.group(1)}: {m.group(2)}"),
            )
            items.append(item)
            seen_tags = False
            continue
        if item is None:
            continue

        t = TAGS_RE.match(line)
        if t:
            item.tags = [s.strip() for s in t.group(1).split(",") if s.strip()]
            seen_tags = True
            continue

        v = VERDICT_RE.match(line)
        if v:
            end_para()
            item.vtype, item.kind, item.label = v.group(1), v.group(2).lower(), v.group(3).strip()
            block = []
            continue

        if line.strip():
            para.append(line.strip())
        else:
            end_para()
    end_block()
    end_para()
    return items


def index_sections(docs_dir: Path) -> dict[str, str]:
    """Map "page.md#anchor" to its heading text for every heading in the site."""
    out = {}
    for path in docs_dir.rglob("*.md"):
        src = path.relative_to(docs_dir).as_posix()
        if src.startswith("archive/"):
            continue
        text = path.read_text(encoding="utf-8")
        for m in re.finditer(r"^#{2,4} (.+?)\s*$", text, re.M):
            heading = m.group(1)
            explicit = re.search(r"\{\s*#([\w-]+)\s*\}\s*$", heading)
            heading = re.sub(r"\s*\{[^}]*\}\s*$", "", heading)
            anchor = explicit.group(1) if explicit else slugify(_plain(heading), "-")
            out[f"{src}#{anchor}"] = _plain(heading)
    return out


def validate(items: list[NewsItem], docs_dir: Path) -> list[str]:
    problems = []
    for it in items:
        where = f"news item {it.date} '{it.title[:50]}'"
        if not it.label:
            problems.append(f"{where}: no verdict or coverage block")
            continue
        if not it.bottom_line:
            problems.append(f"{where}: verdict block has no bottom line")
        if not it.owned_by:
            problems.append(f"{where}: verdict block has no 'Owned by' line")
        if not it.controls:
            problems.append(f"{where}: verdict table links no control")
        for _, target in it.controls:
            page = target.partition("#")[0]
            if page.startswith("archive/") or not (docs_dir / page).exists():
                problems.append(f"{where}: control link to {target} is not a current page")
    return problems


# ── rendering ──────────────────────────────────────────────────────────────

def _fmt_date(d: date) -> str:
    return f"{d.day} {d.strftime('%b %Y')}"


def render_latest(items: list[NewsItem], count: int = 3) -> str:
    cards = []
    for it in items[:count]:
        cards.append(
            f'<a class="airs-rd-news__item" href="/news/#{it.anchor}">'
            f'<span class="airs-rd-verdict airs-rd-verdict--{VERDICT_CLASS[it.vtype]}">'
            f'{"Incident" if it.kind == "verdict" else "Research"}</span>'
            f'<span class="airs-rd-news__date">{_fmt_date(it.date)}</span>'
            f'<span class="airs-rd-news__title">{html.escape(it.title)}</span>'
            f'<span class="airs-rd-news__bottom">{html.escape(it.bottom_line)}</span>'
            "</a>"
        )
    return '<div class="airs-rd-news__grid">' + "".join(cards) + "</div>\n"


def _verdict_summary(items: list[NewsItem]) -> tuple[list[NewsItem], dict[str, int], list[NewsItem], str]:
    """Incidents, their verdict counts, the excluded coverage items, and the date span of the incidents."""
    v = [i for i in items if i.kind == "verdict"]
    c = [i for i in items if i.kind == "coverage"]
    counts = {k: sum(1 for i in v if i.vtype == k) for k in VERDICT_CLASS}
    span = f"{_fmt_date(min(i.date for i in v))} to {_fmt_date(max(i.date for i in v))}" if v else ""
    return v, counts, c, span


def scoreline(items: list[NewsItem]) -> str:
    v, n, c, span = _verdict_summary(items)
    line = (
        f"Retrospective assessment of the {len(v)} incidents on the news page ({span}): "
        f"the controls on this site, in place as described, would have prevented {n['success']}, "
        f"contained {n['warning']}, and not prevented {n['danger']}."
    )
    if c:
        line += (
            f" The {len(c)} research, guidance, and product items, including those rated "
            "Partly covered, are not counted."
        )
    return line


def render_scoreboard(items: list[NewsItem]) -> str:
    v = [i for i in items if i.kind == "verdict"]
    c = [i for i in items if i.kind == "coverage"]
    lines = [
        "| Verdict | Incidents |",
        "|---|---|",
    ]
    for vtype, label in (("success", "Prevented"), ("warning", "Contained"), ("danger", "Not prevented")):
        hits = [i for i in v if i.vtype == vtype]
        links = ", ".join(f"[{_fmt_date(i.date)}](#{i.anchor})" for i in hits) or "None"
        lines.append(f"| **{label}** ({len(hits)}) | {links} |")
    out = "\n".join(lines)
    if c:
        out += (
            f"\n\nA further {len(c)} entries are research, guidance, or product launches rather than "
            "incidents. Those carry a **coverage** rating instead: whether the controls on this site already "
            "do what the item calls for."
        )
    return out


def render_scoreline_md(items: list[NewsItem]) -> str:
    v, n, c, span = _verdict_summary(items)
    out = (
        f"Of the **{len(v)} incidents** on this page ({span}), the controls on this site, in place as described, would have "
        f"**prevented {n['success']}** and **contained {n['warning']}**. "
        f"It would **not have prevented {n['danger']}**. These are retrospective assessments made "
        "from public reporting, not results from a deployment."
    )
    if c:
        out += (
            f" The {len(c)} research, guidance, and product items carry a coverage rating "
            "(Covered, Partly covered, Not covered) and are not part of this count."
        )
    return out


def _section_label(target: str) -> str:
    page = target.partition("#")[0]
    title = _page_titles.get(page, page)
    section = _sections.get(target)
    return f"{title}: {section}" if section and "#" in target else title


def render_top_controls(items: list[NewsItem], limit: int = 6) -> str:
    """Count prevented and contained incidents by the section of the site each control links to."""
    counts: dict[str, int] = {}
    for it in items:
        if it.kind == "verdict" and it.vtype in ("success", "warning"):
            for target in {t for _, t in it.controls}:
                counts[target] = counts.get(target, 0) + 1
    top = sorted(counts.items(), key=lambda kv: (-kv[1], kv[0]))[:limit]
    rows = [f"| [{_md_escape(_section_label(t))}]({t}) | {n} |" for t, n in top]
    return "| Control | Incidents it prevented or contained |\n|---|---|\n" + "\n".join(rows)


def _after_first_sentence(text: str) -> str:
    """Drop the verdict sentence ("The controls would not have prevented this.") that the list already implies."""
    head, sep, rest = text.partition(". ")
    return rest if sep and rest else text


def _owner(text: str) -> str:
    """The first function named in an "Owned by" line, normalised."""
    head = re.split(r"[.,;(]| and | for | at | as | who | which | through ", text, maxsplit=1)[0].strip()
    head = {"The vendor": "Vendors and product security", "Vendors": "Vendors and product security",
            "The model provider": "Model providers"}.get(head, head)
    return head[:1].upper() + head[1:]


def render_limits(items: list[NewsItem]) -> str:
    out = []
    missed = [i for i in items if i.kind == "verdict" and i.vtype == "danger"]
    if missed:
        out.append("**Incidents the controls would not have prevented:**\n")
        out += [f"- [{_md_escape(i.title)}](#{i.anchor}). {_after_first_sentence(i.bottom_line)}" for i in missed]
        out.append("")
    gaps = [i for i in items if i.owned_by.startswith("Nobody yet")]
    if gaps:
        out.append("**Open gaps**, where nobody owns the problem yet:\n")
        out += [f"- [{_md_escape(i.title)}](#{i.anchor})" for i in gaps]
        out.append("")
    owners: dict[str, int] = {}
    for it in items:
        if it.owned_by and not it.owned_by.startswith("Nobody yet"):
            o = _owner(it.owned_by)
            owners[o] = owners.get(o, 0) + 1
    if owners:
        out.append("**Who owns what the controls do not cover**, across every entry on this page "
                   "(see [Who owns what](traditional-controls.md#who-owns-what)):\n")
        out.append("| Owner | Entries |\n|---|---|")
        for owner, n in sorted(owners.items(), key=lambda kv: (-kv[1], kv[0])):
            out.append(f"| {owner} | {n} |")
    return "\n".join(out)


def _next_links(it: NewsItem) -> list[tuple[str, str, str]]:
    """Pick the site pages most worth opening after reading an entry.

    Returns (kind, label, target) in reading order: the threats the entry
    links to, then guides, then the controls named in the verdict table.
    """
    threats, guides = [], []
    seen: set[str] = set()
    control_targets = {t for _, t in it.controls}
    for _, target in it.links:
        page = target.partition("#")[0]
        if target in NEXT_SKIP or page in NEXT_SKIP or target in control_targets or page == NEWS_SRC:
            continue
        if page == THREATS_SRC and "#" in target:
            if target not in seen:
                seen.add(target)
                threats.append(("Threat", _sections.get(target, _page_titles.get(page, page)), target))
        elif page not in seen:
            seen.add(page)
            guides.append(("Guide", _page_titles.get(page, page), target))
    # One control per page: several links to the same page add nothing.
    controls, pages = [], set()
    for _, target in it.controls:
        page = target.partition("#")[0]
        if page not in pages:
            pages.add(page)
            controls.append(("Control", _section_label(target), target))
    picks = threats[:2] + guides[:2]
    return picks + controls[: min(2, max(0, 5 - len(picks)))]


def render_next(it: NewsItem) -> str:
    links = _next_links(it)
    if not links:
        return ""
    rows = "\n".join(
        f'- <span class="news-next__kind">{kind}</span> [{_md_escape(label)}]({target})'
        for kind, label, target in links
    )
    return (
        '<div class="news-next" markdown>\n'
        '<p class="news-next__title">Read next</p>\n\n'
        f"{rows}\n\n"
        "</div>\n"
    )


def add_next_panels(markdown: str, items: list[NewsItem]) -> str:
    """Insert each entry's "Read next" panel straight after its verdict block."""
    by_anchor = {it.anchor: it for it in items}
    out: list[str] = []
    current: NewsItem | None = None
    pending = False
    for line in markdown.split("\n"):
        m = HEADING_RE.match(line)
        if m:
            current = by_anchor.get(heading_anchor(f"{m.group(1)}: {m.group(2)}"))
            pending = False
        elif current is not None and VERDICT_RE.match(line):
            pending = True
        elif pending and line.strip() and not line.startswith("    "):
            panel = render_next(current)
            if panel:
                out += [panel]
            pending = False
            current = None
        out.append(line)
    return "\n".join(out)


def _md_escape(text: str) -> str:
    return text.replace("|", "\\|").replace("[", "\\[").replace("]", "\\]")


def render_feed(items: list[NewsItem], site_url: str) -> str:
    base = site_url.rstrip("/") + "/"
    updated = items[0].date if items else date.today()
    entries = []
    for it in items:
        url = f"{base}news/#{it.anchor}"
        when = datetime(it.date.year, it.date.month, it.date.day, tzinfo=timezone.utc).isoformat()
        prefix = "Verdict" if it.kind == "verdict" else "Coverage"
        content = f"{prefix}: {it.label}. {it.bottom_line}\n\n{it.summary}"
        entries.append(
            "  <entry>\n"
            f"    <title>{xml_escape(it.title)}</title>\n"
            f'    <link href="{xml_escape(url)}"/>\n'
            f"    <id>{xml_escape(url)}</id>\n"
            f"    <updated>{when}</updated>\n"
            + "".join(f'    <category term="{xml_escape(t)}"/>\n' for t in it.tags)
            + f"    <summary>{xml_escape(content)}</summary>\n"
            "  </entry>\n"
        )
    feed_updated = datetime(updated.year, updated.month, updated.day, tzinfo=timezone.utc).isoformat()
    return (
        '<?xml version="1.0" encoding="utf-8"?>\n'
        '<feed xmlns="http://www.w3.org/2005/Atom">\n'
        "  <title>AI Runtime Security News</title>\n"
        "  <subtitle>Agentic AI incidents and research, each checked against the controls on this site.</subtitle>\n"
        f'  <link href="{base}news/"/>\n'
        f'  <link rel="self" href="{base}feed.xml"/>\n'
        f"  <id>{base}news/</id>\n"
        f"  <updated>{feed_updated}</updated>\n"
        + "".join(entries)
        + "</feed>\n"
    )


# ── mkdocs events ──────────────────────────────────────────────────────────

def on_config(config, **kwargs):
    global _items, _sections
    docs_dir = Path(config["docs_dir"])
    news_path = docs_dir / NEWS_SRC
    _page_titles.clear()
    for path in docs_dir.rglob("*.md"):
        text = path.read_text(encoding="utf-8")
        m = FM_TITLE_RE.match(text) or H1_RE.search(text)
        if m:
            _page_titles[path.relative_to(docs_dir).as_posix()] = _plain(m.group(1).strip('"'))
    _sections = index_sections(docs_dir)
    _items = parse_news(news_path.read_text(encoding="utf-8")) if news_path.exists() else []
    for problem in validate(_items, docs_dir):
        log.warning(problem)
    if _items:
        config["extra"]["news_latest"] = _items[0].date.isoformat()
    return config


def on_page_markdown(markdown, page, config, files, **kwargs):
    if not _items:
        return markdown
    src = page.file.src_uri

    if src == "README.md" and "<!-- NEWS_LATEST -->" in markdown:
        return markdown.replace("<!-- NEWS_LATEST -->", render_latest(_items))

    if src == NEWS_SRC:
        for marker, render in (
            ("<!-- NEWS_SCOREBOARD -->", render_scoreboard),
            ("<!-- NEWS_SCORELINE -->", render_scoreline_md),
            ("<!-- NEWS_TOP_CONTROLS -->", render_top_controls),
            ("<!-- NEWS_LIMITS -->", render_limits),
        ):
            markdown = markdown.replace(marker, render(_items))
        return add_next_panels(markdown, _items)

    return markdown


def on_post_build(config, **kwargs):
    if not _items:
        return
    site_url = config.get("site_url") or "https://airuntimesecurity.io/"
    out = Path(config["site_dir"]) / "feed.xml"
    out.write_text(render_feed(_items, site_url), encoding="utf-8")
