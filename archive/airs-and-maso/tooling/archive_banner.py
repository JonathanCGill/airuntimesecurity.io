"""MkDocs hook: mark archived pages.

Everything under docs/archive/ is the site as it stood before the December
2026 consolidation. It stays published so links and citations keep working,
and so any page can be brought back, but it is no longer maintained.

This hook adds a banner to the top of every archived page pointing to the
current guidance, and keeps archived pages out of the site search so readers
land on the maintained pages first.
"""

from __future__ import annotations

import posixpath

ARCHIVE_DIR = "archive/"

# The archive's own index explains the archive, so it needs no banner. Nothing
# in the current site links into the archive, and the hook does nothing once
# docs/archive/ is removed.
NO_BANNER = {"archive/README.md"}


def on_page_markdown(markdown, page, config, files, **kwargs):
    src = page.file.src_uri
    if not src.startswith(ARCHIVE_DIR):
        return markdown
    if src in NO_BANNER:
        return markdown
    page.meta.setdefault("search", {})["exclude"] = True
    home = posixpath.relpath("README.md", posixpath.dirname(src) or ".")
    principles = posixpath.relpath("principles.md", posixpath.dirname(src) or ".")
    banner = (
        '!!! warning "Archived December 2026"\n'
        "    This page is from the earlier version of the site. It is kept so links and "
        "citations keep working, but it is no longer maintained. The current guidance "
        f"starts at [the home page]({home}) and [the principles]({principles}).\n\n"
    )
    # Put the banner under the page's H1 when it opens with one, so the
    # title still comes first.
    lines = markdown.split("\n")
    for i, line in enumerate(lines):
        if not line.strip():
            continue
        if line.startswith("# "):
            return "\n".join(lines[: i + 1] + ["", banner] + lines[i + 1 :])
        break
    return banner + markdown
