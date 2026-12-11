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


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
