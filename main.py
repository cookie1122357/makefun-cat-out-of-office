"""Cat's Out-of-Office entry.

Final auto-reply: clean laundry, treats via the void, blame the dog.
"""

import os

LINE = (
    "Out of office: asleep on clean laundry. For treats, scream into "
    "the void. Any suspicious activity was the dog."
)

LIMIT = 200


def check(line):
    if not line.strip() or "\n" in line or "\r" in line:
        raise ValueError("entry must be one non-blank line")
    if len(line) > LIMIT:
        raise ValueError(f"entry is {len(line)} chars, over {LIMIT}")


def main():
    check(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
