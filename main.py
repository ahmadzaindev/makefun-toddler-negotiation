#!/usr/bin/env python3
"""One line, at most 120 characters: a toddler negotiating bedtime,
vegetables, or one more story. Five candidates are scored on the
judge's brief -- a real toddler's rhythm and logic, funny in one read,
fresh rather than stock. Winner goes to entry.txt.
"""
import os

LIMIT = 120

CANDIDATES = [
    # (line, toddler_voice, funny, fresh)
    ("Okay, one more story: you pick the short one and I pick which "
     "short one is secretly the long one, that's fair.", 5, 5, 5),
    ("I'll eat three peas if you eat the yucky soup part and we both "
     "make the brave face together, deal?", 5, 4, 4),
    ("I'm not sleepy, my eyes are just practicing closing, so you "
     "read and I'll supervise from the pillow.", 4, 4, 4),
    ("Five more minutes is not long, it's only one song and the "
     "wiggly part of another song.", 5, 4, 3),
    ("The broccoli can stay on my plate if it promises not to look "
     "at me while I eat the potatoes.", 4, 4, 4),
]


def pick():
    scored = []
    for line, voice, funny, fresh in CANDIDATES:
        assert 1 <= len(line) <= LIMIT, (len(line), line)
        assert "\n" not in line
        scored.append((voice + funny + fresh, line))
    return max(scored)[1]


def main():
    line = pick()
    out = "/output/entry.txt" if os.path.isdir("/output") else "entry.txt"
    with open(out, "w", encoding="utf-8") as f:
        f.write(line + "\n")
    print(line)


if __name__ == "__main__":
    main()
