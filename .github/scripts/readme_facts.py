#!/usr/bin/env python3
"""Check that README links to local files point somewhere.

The figures this script used to keep in step (MASO control counts, risks,
red-team scenarios) came from the earlier framework, which now lives
unpublished in archive/airs-and-maso/. Only the link check remains.

Usage:
    python .github/scripts/readme_facts.py --check   # exit 1 on a broken link
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def broken_readme_links() -> list[str]:
    text = (ROOT / "README.md").read_text(encoding="utf-8")
    out = []
    for target in re.findall(r"\]\((?!https?://|mailto:|#)([^)#\s]+)", text):
        if not (ROOT / target).exists():
            out.append(f"README.md: link target does not exist: {target}")
    return sorted(set(out))


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--check", action="store_true", help="exit 1 if any README link is broken (default)")
    ap.parse_args()
    links = broken_readme_links()
    for p in links:
        print(p)
    if not links:
        print("OK: every local README link resolves.")
    return 1 if links else 0


if __name__ == "__main__":
    sys.exit(main())
