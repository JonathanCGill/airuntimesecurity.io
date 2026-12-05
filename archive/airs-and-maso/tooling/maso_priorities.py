"""MkDocs hook: MASO control priorities.

docs/maso/controls/priorities.yaml gives every MASO control one priority:
must, should, would, or archived. This hook:

- adds a priority badge to each active control row on the domain pages,
- fills the markers on docs/maso/essentials.md with generated lists, so the
  Essentials page can never drift from the domain pages,
- warns at build time when a control has no priority, when an archived
  control is still in an active table, or when the YAML names a control
  that does not exist.

Active controls are rows that start a line: `| **IA-1.1** Title | ... |`.
Archived controls sit in an indented table inside the collapsed "Archived
Controls" section at the foot of their domain page, so they are not matched
by the active-row pattern and are not counted in the active control set.
"""

from __future__ import annotations

import logging
import posixpath
import re
from dataclasses import dataclass
from pathlib import Path

import yaml

log = logging.getLogger("mkdocs.hooks.maso_priorities")

CONTROLS_DIR = "archive/maso/controls/"
PRIORITIES_SRC = "archive/maso/controls/priorities.yaml"
ESSENTIALS_SRC = "archive/maso/essentials.md"

# (prefix, file stem, display name), in reading order.
DOMAINS = [
    ("IA", "identity-and-access", "Identity & Access"),
    ("EC", "execution-control", "Execution Control"),
    ("OB", "observability", "Observability"),
    ("SC", "supply-chain", "Supply Chain"),
    ("PG", "prompt-goal-and-epistemic-integrity", "Prompt, Goal & Epistemic Integrity"),
    ("DP", "data-protection", "Data Protection"),
    ("PA", "privileged-agent-governance", "Privileged Agent Governance"),
    ("OI", "objective-intent", "Objective Intent"),
    ("AT", "agentic-task-mandate", "Agentic Task Mandate"),
    ("MC", "model-cognition-assurance", "Model Cognition Assurance"),
    ("EI", "extraction-integrity", "Document Extraction Integrity"),
]
STEMS = {stem: prefix for prefix, stem, _ in DOMAINS}
NAMES = {prefix: name for prefix, _, name in DOMAINS}
FILES = {prefix: stem for prefix, stem, _ in DOMAINS}

ID = r"[A-Z]{2}-\d\.\d+[a-z]?"
ACTIVE_ROW = re.compile(rf"^\| \*\*({ID})\*\* ([^|]+?) \|(.*)$", re.M)
ARCHIVED_ROW = re.compile(rf"^    \| \*\*({ID})\*\* ([^|]+?) \|(.*)$", re.M)
TIER_HEADING = re.compile(r"^### Tier (\d)", re.M)
LINK = re.compile(r"\]\(([^)\s]+)\)")

LEVELS = ("must", "should", "would")
GROUP_ORDER = ["Identity", "Action limits", "Reach and containment", "Inventory", "Visibility and ownership"]
LABEL = {"must": "Must", "should": "Should", "would": "Would"}


@dataclass
class Control:
    cid: str
    title: str
    tier: int
    requirement: str
    stem: str
    archived: bool


_priorities: dict[str, dict] = {}
_definitions: dict[str, str] = {}
_controls: dict[str, Control] = {}


def _sort_key(cid: str) -> list:
    return [cid[:2]] + [int(n) for n in re.findall(r"\d+", cid)] + [cid[-1].isalpha()]


def _cells(rest: str) -> list[str]:
    """Split the rest of a table row into cells. Pipes inside code spans, of
    any backtick length, do not end a cell."""
    cells, cur, i = [], [], 0
    while i < len(rest):
        ch = rest[i]
        if ch == "`":
            run = len(rest[i:]) - len(rest[i:].lstrip("`"))
            fence = "`" * run
            end = rest.find(fence, i + run)
            if end == -1:
                cur.append(rest[i:])
                break
            cur.append(rest[i : end + run])
            i = end + run
            continue
        if ch == "\\" and i + 1 < len(rest):
            cur.append(rest[i : i + 2])
            i += 2
            continue
        if ch == "|":
            cells.append("".join(cur).strip())
            cur = []
        else:
            cur.append(ch)
        i += 1
    if "".join(cur).strip():
        cells.append("".join(cur).strip())
    return cells


def _index(docs_dir: Path) -> dict[str, Control]:
    found: dict[str, Control] = {}
    for prefix, stem, _ in DOMAINS:
        text = (docs_dir / CONTROLS_DIR / f"{stem}.md").read_text(encoding="utf-8")
        tiers = [(m.start(), int(m.group(1))) for m in TIER_HEADING.finditer(text)]
        for m in ACTIVE_ROW.finditer(text):
            cid = m.group(1)
            if not cid.startswith(prefix + "-") or cid in found:
                continue
            tier = max((t for pos, t in tiers if pos < m.start()), default=int(cid[3]))
            cells = _cells(m.group(3))
            found[cid] = Control(cid, m.group(2).strip(), tier, cells[0] if cells else "", stem, False)
        for m in ARCHIVED_ROW.finditer(text):
            cid = m.group(1)
            cells = _cells(m.group(3))
            if cid.startswith(prefix + "-") and cid not in found and cells and cells[0].isdigit():
                req = cells[1] if len(cells) > 1 else ""
                found[cid] = Control(cid, m.group(2).strip(), int(cells[0]), req, stem, True)
    return found


def _validate() -> list[str]:
    problems = []
    for cid, c in _controls.items():
        p = _priorities.get(cid, {}).get("priority")
        if p is None:
            problems.append(f"{cid} has no priority in {PRIORITIES_SRC}")
        elif c.archived and p != "archived":
            problems.append(f"{cid} is in an Archived Controls section but its priority is '{p}'")
        elif not c.archived and p == "archived":
            problems.append(f"{cid} is archived in {PRIORITIES_SRC} but still in an active control table")
        elif p not in LEVELS + ("archived",):
            problems.append(f"{cid} has unknown priority '{p}'")
    for cid in _priorities:
        if cid not in _controls:
            problems.append(f"{PRIORITIES_SRC} names {cid}, which is not in any domain page")
    return problems


def _rebase(text: str) -> str:
    """Rewrite links written relative to maso/controls/ so they resolve from maso/."""

    def repl(m: re.Match[str]) -> str:
        target = m.group(1)
        if target.startswith(("http://", "https://", "#", "mailto:", "/")):
            return m.group(0)
        path, _, frag = target.partition("#")
        new = posixpath.relpath(posixpath.normpath(posixpath.join("archive/maso/controls", path)), "archive/maso")
        return f"]({new}{'#' + frag if frag else ''})"

    return LINK.sub(repl, text)


def _link(c: Control) -> str:
    return f"[**{c.cid}** {c.title}](controls/{c.stem}.md)"


def _by_level(level: str) -> list[Control]:
    return sorted(
        (c for c in _controls.values() if _priorities.get(c.cid, {}).get("priority") == level),
        key=lambda c: _sort_key(c.cid),
    )


def render_counts() -> str:
    rows = ["| Priority | Controls | What it means |", "|---|---|---|"]
    for level in LEVELS + ("archived",):
        label = LABEL.get(level, "Archived")
        rows.append(f"| **{label}** | {len(_by_level(level))} | {_definitions.get(level, '')} |")
    return "\n".join(rows)


def render_must() -> str:
    groups: dict[str, list[Control]] = {}
    for c in _by_level("must"):
        groups.setdefault(_priorities[c.cid].get("group", "Other"), []).append(c)
    out = []
    order = [g for g in GROUP_ORDER if g in groups] + [g for g in groups if g not in GROUP_ORDER]
    for group in order:
        items = groups[group]
        out += [f"### {group}", "", "| Control | Tier | Why it is a must |", "|---|---|---|"]
        out += [f"| {_link(c)} | {c.tier} | {_priorities[c.cid].get('why', '')} |" for c in items]
        out.append("")
    return "\n".join(out).rstrip()


def render_should() -> str:
    out = []
    for prefix, _, name in DOMAINS:
        items = [c for c in _by_level("should") if c.cid.startswith(prefix + "-")]
        if not items:
            continue
        out += [f"### {name}", "", "| Control | Tier | Requirement |", "|---|---|---|"]
        out += [f"| {_link(c)} | {c.tier} | {_rebase(c.requirement)} |" for c in items]
        out.append("")
    return "\n".join(out).rstrip()


def render_would() -> str:
    out = []
    for prefix, _, name in DOMAINS:
        items = [c for c in _by_level("would") if c.cid.startswith(prefix + "-")]
        if not items:
            continue
        out += [f'??? note "{name} ({len(items)})"', ""]
        out += [f"    - {_link(c)}, Tier {c.tier}" for c in items]
        out.append("")
    return "\n".join(out).rstrip()


def render_archived() -> str:
    rows = ["| Control | Domain | Archived because |", "|---|---|---|"]
    for c in _by_level("archived"):
        rows.append(f"| {_link(c)} | {NAMES[c.cid[:2]]} | {_priorities[c.cid].get('reason', '')} |")
    return "\n".join(rows)


def _badge(m: re.Match[str]) -> str:
    level = _priorities.get(m.group(2), {}).get("priority")
    if level not in LEVELS:
        return m.group(0)
    return f'{m.group(1)} <span class="maso-prio maso-prio--{level}" title="{LABEL[level]} have">{LABEL[level]}</span>{m.group(3)}'


BADGE_ROW = re.compile(rf"^(\| \*\*({ID})\*\* [^|]+?)( \|)", re.M)


# ── mkdocs events ──────────────────────────────────────────────────────────

def on_config(config, **kwargs):
    global _priorities, _definitions, _controls
    docs_dir = Path(config["docs_dir"])
    if not (docs_dir / PRIORITIES_SRC).exists():
        # The archive has been removed: nothing to badge or validate.
        _priorities, _definitions, _controls = {}, {}, {}
        return config
    data = yaml.safe_load((docs_dir / PRIORITIES_SRC).read_text(encoding="utf-8"))
    _priorities = data.get("controls", {})
    _definitions = data.get("definitions", {})
    _controls = _index(docs_dir)
    for problem in _validate():
        log.warning(problem)
    return config


def on_page_markdown(markdown, page, config, files, **kwargs):
    src = page.file.src_uri
    if not _controls:
        return markdown
    if src == ESSENTIALS_SRC:
        for marker, render in (
            ("<!-- MASO_PRIORITY_COUNTS -->", render_counts),
            ("<!-- MASO_MUST -->", render_must),
            ("<!-- MASO_SHOULD -->", render_should),
            ("<!-- MASO_WOULD -->", render_would),
            ("<!-- MASO_ARCHIVED -->", render_archived),
        ):
            markdown = markdown.replace(marker, render())
        return markdown
    if src.startswith(CONTROLS_DIR) and Path(src).stem in STEMS:
        prefix = STEMS[Path(src).stem]
        return BADGE_ROW.sub(lambda m: _badge(m) if m.group(2).startswith(prefix + "-") else m.group(0), markdown)
    return markdown
