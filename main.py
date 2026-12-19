#!/usr/bin/env python3
"""Two Hours Late, One Perfect Excuse -- second shot.

The dream-meeting excuse landed in a crowd of dream excuses, all
scoring the same.  This version leaves the dream entirely: a parent
who has just woken up two hours late, a toddler who has hidden the
car keys in her toy oven, and a negotiation that cost three biscuits
for intelligence that turned out to be a lie.  Panic first, ETA last,
exactly like a real text fired off from the hallway.
"""

from pathlib import Path

OPENING = "Boss, sorry, just woke:"
CRIME = "my toddler hid my keys in her toy oven,"
NEGOTIATION = "took 3 biscuits for intel, then lied."
ETA = "ETA 9:47."

MAX_CHARS = 180
MAX_WORDS_EXCLUSIVE = 25


def build_entry():
    """Assemble the excuse from its beats, in panic order."""
    return f"{OPENING} {CRIME} {NEGOTIATION} {ETA}"


def validate_entry(entry):
    """Hold the text to the gate: 1-180 chars, under 25 words.

    The beats that carry the joke must all survive -- the just-woke
    panic, the toy oven, the three-biscuit bribe, the lie, and the
    precise ETA a boss actually needs.
    """
    if not 1 <= len(entry) <= MAX_CHARS:
        raise ValueError(f"entry is {len(entry)} chars, gate is 1-{MAX_CHARS}")
    words = len(entry.split())
    if words >= MAX_WORDS_EXCLUSIVE:
        raise ValueError(f"entry is {words} words, limit is under 25")
    for beat in ("just woke", "toy oven", "3 biscuits", "then lied", "9:47"):
        if beat not in entry:
            raise ValueError(f"entry is missing the {beat!r} beat")
    entry.encode("utf-8").decode("utf-8")
    return words


def output_path():
    """Where the scorer reads the entry; local fallback for humans."""
    primary = Path("/output")
    try:
        primary.mkdir(parents=True, exist_ok=True)
        probe = primary / ".write-probe"
        probe.write_text("", encoding="utf-8")
        probe.unlink()
        return primary / "entry.txt"
    except OSError:
        fallback = Path("output")
        fallback.mkdir(parents=True, exist_ok=True)
        return fallback / "entry.txt"


def main():
    entry = build_entry()
    words = validate_entry(entry)
    target = output_path()
    target.write_text(entry + "\n", encoding="utf-8")
    print(entry)
    print(f"({len(entry)} chars, {words} words -> {target})")


if __name__ == "__main__":
    main()
