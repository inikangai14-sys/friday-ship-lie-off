"""Friday Ship Lie-Off entry: write the one-line lie to /output/entry.txt.

Standard library only; deterministic -- no network, no clock, no randomness.
Running it twice produces byte-identical output.
"""

import os

LINE = (
    "The bug's been live since Tuesday, so shipping this Friday isn't risky "
    "\u2014 it's three days late."
)


def main() -> None:
    if not (1 <= len(LINE) <= 140):
        raise SystemExit(f"line is {len(LINE)} characters, must be 1-140")
    if LINE != LINE.strip() or "\n" in LINE:
        raise SystemExit("line must be a single non-blank line")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    with open(path, encoding="utf-8") as f:
        written = f.read()
    if written != LINE + "\n":
        raise SystemExit("round-trip check failed: file differs from LINE")
    print(f"wrote {len(LINE)} characters to {path}")


if __name__ == "__main__":
    main()
