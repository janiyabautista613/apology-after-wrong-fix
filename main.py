#!/usr/bin/env python3
"""make.fun entry: The Apology After the Wrong Fix.

Writes one apology line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
"""
import os

ENTRY = (
    "Sorry \u2014 I fixed the crash so confidently I closed the ticket, "
    "then the crash turned out to be the button I clicked to close it."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} chars to {path}")


if __name__ == "__main__":
    main()
