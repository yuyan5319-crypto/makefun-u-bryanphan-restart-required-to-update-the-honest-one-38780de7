#!/usr/bin/env python3
"""Write the honest restart popup line to /output/entry.txt."""

import os

LINE = (
    "Restart required to install updates: yes, right now, with your 40 "
    "unsaved tabs and that document you swore you'd save an hour ago — "
    "'Remind me later' is decorative, restarting in 10 minutes."
)


def main() -> None:
    assert 1 <= len(LINE) <= 199, len(LINE)
    assert LINE.strip()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    with open(path, encoding="utf-8") as f:
        written = f.read().strip()
    assert written == LINE
    print(written)
    print(len(written))


if __name__ == "__main__":
    main()
