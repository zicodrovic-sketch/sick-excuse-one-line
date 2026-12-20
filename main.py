"""Haunted Printer — one-line sick excuse entry (re-entry).

Writes exactly one funny excuse for calling in sick to
/output/entry.txt.
"""
import os

LINE = (
    "On the video call, I unmuted to say I was sick; the team's "
    "captions labeled me 'haunted printer.' Logging off."
)

MAX_CHARS = 160


def main():
    # The gate accepts 1-160 UTF-8 characters of non-blank text on a
    # single line; refuse to emit anything outside that range rather
    # than submit an invalid excuse.
    if not LINE.strip() or not 1 <= len(LINE) <= MAX_CHARS or "\n" in LINE or "\r" in LINE:
        raise SystemExit(
            f"line must be 1-{MAX_CHARS} characters on one line, got {len(LINE)}"
        )
    # Sanity: the re-entry line must stay inside the 1-160 gate.
    assert 1 <= len(LINE) <= MAX_CHARS, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"[{len(LINE)} chars] {LINE}")


if __name__ == "__main__":
    main()
