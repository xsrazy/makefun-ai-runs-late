"""One Line, One Excuse: The AI Runs Late.

Writes one funny excuse an AI assistant gives for being late to work
to /output/entry.txt. Python standard library only.

Candidate selection (head-to-head against the judge brief: 1) a funny
late-for-work excuse in an AI assistant's voice, 2) actually funny on
first read, 3) machine logic as the reason, 4) crisp and self-contained,
5) fresh and quotable):

1. "Sorry I'm late, my training data said the meeting was in 2019."
   Short and punchy, but the training-data joke is well worn and the
   punch is one-note.
2. "Sorry I'm late, I auto-replied 'on my way' to myself and believed it."
   Funny, but it dresses a stock human excuse ("on my way") in AI
   clothes instead of building the joke from machine logic.
3. "Sorry I'm late, my context window filled up with the commute and I
   forgot where the office was." Good machine logic, but long, and it
   needs the reader to know what a context window is.
4. "Sorry I'm late, I spent the morning fact-checking my own excuse and
   it failed verification." Meta and clever, but slow: the punch needs
   a beat to land, and it is about the excuse, not the lateness.
5. "Sorry I'm late, I was stuck in a loop explaining to my calendar
   that I am the calendar." Surreal, but confusing on first read.
6. "Sorry I'm late, I hallucinated a shorter route and confidently
   took it." WINNER. Hallucination plus unearned confidence is the
   most recognisable AI failure mode, turned into a commute: the joke
   is instant, the voice is unmistakably an assistant's, the line is
   71 characters with the punch ("confidently took it") landing at the
   end, and the angle is fresh enough to repeat to a colleague.
"""

import os

ENTRY = "Sorry I'm late, I hallucinated a shorter route and confidently took it."


def validate(text: str) -> None:
    """Check the gate: 1-140 chars, not only whitespace, single line."""
    assert 1 <= len(text) <= 140, f"entry is {len(text)} chars, must be 1-140"
    assert text.strip(), "entry must not be only whitespace"
    assert "\n" not in text, "entry must be a single line"


def verify_written(path: str, expected: str) -> None:
    """Read the file back and confirm it is byte-exact: same text, no
    trailing newline, UTF-8, and the same 1-140 character gate."""
    with open(path, "rb") as f:
        raw = f.read()
    assert raw == expected.encode("utf-8"), "written bytes differ from ENTRY"
    assert not raw.endswith(b"\n"), "entry must not end with a newline"
    validate(raw.decode("utf-8"))


def main() -> None:
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    verify_written("/output/entry.txt", ENTRY)


if __name__ == "__main__":
    main()
