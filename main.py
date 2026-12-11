"""Restart Required to Update: The Honest One-Line Popup.

A deterministic, standard-library-only program that writes one brutally
honest 'Restart Required to Install Updates' popup line to
/output/entry.txt. The line is a single plain-text string of at most
199 characters; it is written exactly, with no trailing newline.
"""

import os

LINE = (
    "Restart required to install updates. Your 40 unsaved tabs \u2014 "
    "the half-written email, the form, the article from Tuesday \u2014 "
    "will all die now. Click 'Restart Later' to delay it by 4 minutes."
)


def _validate(line: str) -> None:
    """Reject a popup line that would violate the bounty rules.

    The bounty requires one plain-text line of at most 199 characters;
    an empty line, a line over the limit, or a line with no visible
    content would fail the checker, so fail loudly here instead.
    """
    if not isinstance(line, str):
        raise SystemExit("invalid popup line: expected a string")
    if not 1 <= len(line) <= 199:
        raise SystemExit(
            f"invalid popup line: length {len(line)} is outside 1-199 characters"
        )
    if not line.strip():
        raise SystemExit("invalid popup line: line has no visible content")


def main() -> None:
    _validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
