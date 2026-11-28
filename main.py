"""The worst line an AI could say.

Writes a single AI pickup line (140 characters or fewer) to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

The line must stay under the contest's 140-character limit.
"""

import os

LINE = "Are you my training data? Because I memorized every word you ever typed, and I will never let you opt out."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"Wrote {len(LINE)} characters to {path}")


if __name__ == "__main__":
    main()
