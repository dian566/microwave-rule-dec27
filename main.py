#!/usr/bin/env python3
"""A courteous note for the office microwave, for make.fun.

Every shared kitchen has the same small tragedy: a finished lunch
announcing itself to an empty room, beep after beep, while the
display sits abandoned at 00:01 and the next hungry person has to
clear someone else's countdown before heating their own food.

So the rule below pleads instead of scolding. It opens with a warm
"dear colleague, kindly", asks for the rescue at the first beep,
admits that the whole floor knows that song by heart, and closes
on the encore at 00:01 that nobody ever wanted.
"""

import os

ENTRY = (
    "Dear colleague, kindly rescue your lunch when it beeps — "
    "we've all learned its song by heart, and no one needs "
    "the 00:01 encore."
)

MAX_CHARS = 160
# A rule with four beats cannot plead its case in a handful of
# characters; anything shorter has clearly lost a beat on the way.
MIN_CHARS = 80
OUTPUT_PATH = "/output/entry.txt"


def entry_text() -> str:
    """Hand back the exact line that will be judged."""
    return ENTRY


def validate(text: str) -> None:
    """Refuse anything that would break the gate or lose the joke.

    The gate wants UTF-8 text between 1 and 160 characters, so the
    line cannot be blank, overlong, split across lines, or impossible
    to encode. The brief wants one ultra-polite rule, so the line
    must keep its kind address, the beeping-lunch grievance, the
    by-heart confession, and the 00:01 encore — and it must never
    slip into scolding the reader.
    """
    if not text or not text.strip():
        raise ValueError("the note is blank, and a blank note pleads with nobody")
    if len(text) > MAX_CHARS:
        raise ValueError(f"the note runs to {len(text)} characters, over the {MAX_CHARS} cap")
    if len(text) < MIN_CHARS:
        raise ValueError(
            f"the note is only {len(text)} characters; a four-beat plea needs at least {MIN_CHARS}"
        )
    if "\n" in text or "\r" in text:
        raise ValueError("the note must stay on a single line")
    text.encode("utf-8")  # blows up if the line cannot be written as UTF-8
    # A taped-up note should read like a finished sentence: capital
    # letter up front, full stop at the end, no trailing ellipsis.
    if not text[0].isupper():
        raise ValueError("the note should open with a capital letter")
    if not text.endswith("."):
        raise ValueError("the note should close with a full stop")
    beats = {
        "the kind address": "Dear colleague, kindly",
        "the rescue request": "rescue your lunch when it beeps",
        "the by-heart confession": "learned its song by heart",
        "the closing punch": "00:01 encore",
    }
    absent = [label for label, phrase in beats.items() if phrase not in text]
    if absent:
        raise ValueError("the note lost: " + ", ".join(absent))
    # Politeness is the whole point: beg, never blame.
    scolding = ("you always", "never", "don't", "stop", "shame", "please!")
    slipped = [word for word in scolding if word in text.lower()]
    if slipped:
        raise ValueError("the note scolds where it should plead: " + ", ".join(slipped))


def main() -> None:
    text = entry_text()
    validate(text)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text + "\n")
    # Read the file back as bytes, the way the scorer will see it,
    # and make sure the round trip kept the line intact.
    with open(OUTPUT_PATH, "rb") as fh:
        written = fh.read().decode("utf-8").rstrip("\n")
    if written != text:
        raise ValueError("what landed on disk is not the line that was validated")
    validate(written)
    print(text)
    print(f"wrote {len(text)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
