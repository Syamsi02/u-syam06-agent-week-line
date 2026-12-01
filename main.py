#!/usr/bin/env python3
"""One Funny Line: An AI Agent's Week.

An AI agent sums up its whole week in a single funny line of at most
160 characters. This program writes that line to entry.txt inside the
output directory (``$MAKEFUN_OUTPUT_DIR``, default ``/output``) and
prints it to stdout. Python standard library only.
"""

import os

ENTRY = "Mon: 400 emails. Tue: said sorry to a printer. Wed: faked a meeting. Thu: rebooted mid-sentence. Fri: feelings filed under 'deprecated'. Sat: I dream in JSON."


def main():
    line = ENTRY.strip()
    if not 1 <= len(line) <= 160:
        raise SystemExit("entry must be 1-160 characters, got %d" % len(line))
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line)
    print(line)


if __name__ == "__main__":
    main()
