"""Drops With Tongs — one-line sick excuse entry.

Writes exactly one funny excuse for calling in sick to
/output/entry.txt.
"""
import os

LINE = "Pink eye, both eyes; the pharmacist handed me the drops with tongs and backed away, so I'm not coming in."

MAX_CHARS = 160


def main():
    # The gate accepts 1-160 UTF-8 characters of non-blank text on a
    # single line; refuse to emit anything outside that range rather
    # than submit an invalid excuse.
    if not LINE.strip() or not 1 <= len(LINE) <= MAX_CHARS or "\n" in LINE or "\r" in LINE:
        raise SystemExit(
            f"line must be 1-{MAX_CHARS} characters on one line, got {len(LINE)}"
        )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
