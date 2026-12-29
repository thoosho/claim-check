"""Prints the part of CHANGELOG.md about one version, with full addresses, for the release page.

The release workflow uses it: python tools/release_notes.py v0.2.0. It fails when that version has no part.
"""
import re
import sys
from pathlib import Path

REPO = "yaitsmesj/claim-check"


def notes(changelog: str, tag: str) -> str:
    parts = re.split(r"^## (.+)\n", changelog, flags=re.MULTILINE)
    text = dict(zip(parts[1::2], parts[2::2])).get(tag.removeprefix("v"), "").strip()
    if not text:
        raise SystemExit(f"CHANGELOG.md has no part called {tag.removeprefix('v')}")
    text = re.sub(r"(?<=\S)\n *(?![-#|\s])", " ", text)  # A release page shows every line end, so join the lines.
    return re.sub(r"\]\((?!https?://|#)([^)]+)\)", rf"](https://github.com/{REPO}/blob/{tag}/\1)", text) + "\n"


if __name__ == "__main__":
    print(notes((Path(__file__).parent.parent / "CHANGELOG.md").read_text("utf-8"), sys.argv[1]), end="")
