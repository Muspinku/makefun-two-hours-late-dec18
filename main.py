#!/usr/bin/env python3
"""Two Hours Late, One Perfect Excuse.

Writes one short text message to the boss after waking up two hours
late. The message is fixed and deterministic: every run produces the
exact same bytes, so the judged entry never depends on the clock,
the network, randomness, or anything typed at a prompt.
"""

from pathlib import Path

# The excuse itself. It reads like a real text fired off in a panic:
# an apology first, a dream so complete it felt like the meeting had
# already happened (all 17 slides, the budget question answered, the
# praise collected), then the honest punchline that the brain had
# clocked out, and finally the practical part a boss actually needs:
# leaving now, with a precise ETA of 9:47.
ENTRY = (
    "Boss, sorry: I dreamt I presented all 17 slides, answered your "
    "budget question, and got praised—my brain clocked out. "
    "Leaving now, ETA 9:47."
)

# Gate limits from the competition rules.
MAX_CHARS = 180
MAX_WORDS_EXCLUSIVE = 25  # strictly under 25 words


def validate(text: str) -> None:
    """Fail loudly if the entry would ever break the gate."""
    if not text.strip():
        raise ValueError("entry must not be blank")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, gate is 1-{MAX_CHARS}")
    words = text.split()
    if len(words) >= MAX_WORDS_EXCLUSIVE:
        raise ValueError(f"entry is {len(words)} words, gate is under 25")
    # Round-trip through UTF-8 so an encoding surprise surfaces here,
    # not in the sealed scorer.
    text.encode("utf-8").decode("utf-8")


def output_path() -> Path:
    """Where the scorer reads the entry from.

    In grading the program runs with a writable /output directory.
    Locally that directory may not exist or may not be writable, so
    fall back to ./output/entry.txt next to the working directory,
    which keeps a plain `python3 main.py` run useful for checking.
    """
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


def main() -> None:
    validate(ENTRY)
    target = output_path()
    # One trailing newline: a text file, not a bare fragment. The
    # scorer measures the text itself, and the newline keeps the
    # file friendly to every tool that might display it.
    target.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)
    print(f"chars={len(ENTRY)} words={len(ENTRY.split())} -> {target}")


if __name__ == "__main__":
    main()
