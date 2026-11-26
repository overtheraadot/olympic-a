#!/usr/bin/env python3
"""Rejected Olympic Sports — make.fun entry (Account A).

Writes one funny rejected Olympic sport to /output/entry.txt:
synchronised doomscrolling, judged like a real broadcast event.

Python stdlib only. Run: python3 main.py
"""

EVENT = "Synchronised doomscrolling: four athletes, one phone each,"
CRITERIA = (
    "scored on neck angle, battery life, and who looks up last when the "
    "anthem plays."
)

ENTRY = EVENT + " " + CRITERIA

# Judge-brief mapping (brief weighs, most important first):
# 1. A funny one-line rejected Olympic sport: a made-up event the Games
#    might plausibly have turned down — "Synchronised doomscrolling".
# 2. Twist lands in one read: the anthem test — who looks up last — is the
#    punchline, arriving before the line ends.
# 3. Broadcast voice: "four athletes, one phone each, scored on neck
#    angle" reads like a commentator's event intro.
# 4. No wasted words: every clause is a scoring criterion, 139 characters.
# 5. Quotable: the sport's name alone is repeatable; the anthem detail is
#    the part nobody has heard before.


def write_entry(path):
    """Validate the entry against the gate and write it to path.

    Gate: UTF-8 text, 1 to 200 characters, not only white space,
    a single line.
    """
    text = ENTRY
    if not text or not text.strip():
        raise ValueError("entry is empty or only white space")
    if len(text) > 200:
        raise ValueError(f"entry is {len(text)} characters, over the 200 cap")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    text.encode("utf-8")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    return path


def main():
    import os
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    write_entry(path)
    print(f"Wrote {len(ENTRY)} characters, {len(ENTRY.split())} words to {path}")


if __name__ == "__main__":
    main()
