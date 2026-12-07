"""MkDocs hook: write a clean sitemap.xml.

MkDocs generates sitemap.xml on its own, but that version lists the 404 page
and stamps every URL with the build date, so search engines see the whole
site as changed on every deploy. This hook rewrites sitemap.xml (and
sitemap.xml.gz) after the build with:

- every built page except the 404 page and pages marked `sitemap: false`
  in their front matter,
- `lastmod` set to the date of the last git commit that touched the page's
  source file, falling back to the build date when git has no history for it.

The deploy workflow checks out full history (`fetch-depth: 0`), so the git
dates are accurate in CI.
"""

from __future__ import annotations

import gzip
import logging
import subprocess
from datetime import date
from pathlib import Path
from xml.sax.saxutils import escape as xml_escape

log = logging.getLogger("mkdocs.hooks.sitemap")

_pages: list[tuple[str, str]] = []


def _git_date(path: str) -> str | None:
    try:
        out = subprocess.run(
            ["git", "log", "-1", "--format=%cs", "--", path],
            capture_output=True,
            text=True,
            check=True,
        ).stdout.strip()
    except (OSError, subprocess.CalledProcessError):
        return None
    return out or None


def on_pre_build(config, **kwargs):
    _pages.clear()


def on_page_context(context, page, config, nav, **kwargs):
    if page.file.src_uri == "404.md" or page.meta.get("sitemap") is False:
        return context
    if page.canonical_url:
        lastmod = _git_date(page.file.abs_src_path) or date.today().isoformat()
        _pages.append((page.canonical_url, lastmod))
    return context


def on_post_build(config, **kwargs):
    entries = sorted(set(_pages))
    lines = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">',
    ]
    for loc, lastmod in entries:
        lines.append("  <url>")
        lines.append(f"    <loc>{xml_escape(loc)}</loc>")
        lines.append(f"    <lastmod>{lastmod}</lastmod>")
        lines.append("  </url>")
    lines.append("</urlset>")
    xml = "\n".join(lines) + "\n"

    site_dir = Path(config["site_dir"])
    (site_dir / "sitemap.xml").write_text(xml, encoding="utf-8")
    with open(site_dir / "sitemap.xml.gz", "wb") as raw:
        with gzip.GzipFile(fileobj=raw, mode="wb", mtime=0) as fh:
            fh.write(xml.encode("utf-8"))
    log.info("sitemap.xml written with %d URLs", len(entries))
