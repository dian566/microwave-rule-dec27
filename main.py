#!/usr/bin/env python3
"""One Polite Rule for the Office Microwave — a make.fun entry.

The grievance every office knows but the brief's examples skip:
the lunch that beeps, and beeps, while its owner is nowhere,
and the timer abandoned at 00:01 for the next person to clear.
The rule stays ultra-polite — dear colleague, kindly — and
lands on the encore nobody asked for.
"""

import os

ENTRY = (
    "Dear colleague, kindly rescue your lunch when it beeps — "
    "we've all learned its song by heart, and no one needs "
    "the 00:01 encore."
)

MAX_CHARS = 160
OUTPUT_PATH = "/output/entry.txt"


def entry_text() -> str:
    """Return the microwave rule, exactly as the judge reads it."""
    return ENTRY


def validate(text: str) -> None:
    """Fail loudly if the rule would break the gate or the brief.

    Gate: UTF-8 text of 1 to 160 characters, not only white space.
    Brief: one ultra-polite rule for a shared office microwave —
    so it must stay a single line, keep its polite address, name
    the beeping-lunch grievance, and end on the 00:01 punch.
    """
    if not text or not text.strip():
        raise ValueError("entry is empty or only white space")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, cap is {MAX_CHARS}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be one line, with no line breaks")
    text.encode("utf-8")  # raises if it cannot be written as UTF-8
    required = {
        "polite address": "Dear colleague, kindly",
        "the grievance": "rescue your lunch when it beeps",
        "the shared truth": "learned its song by heart",
        "the punch": "00:01 encore",
    }
    missing = [name for name, needle in required.items() if needle not in text]
    if missing:
        raise ValueError("entry is missing: " + ", ".join(missing))
    # Ultra-polite, never scolding: the sign pleads, it does not blame.
    scolding = ("you always", "never", "don't", "stop", "shame", "please!")
    found = [word for word in scolding if word in text.lower()]
    if found:
        raise ValueError("entry scolds instead of pleading: " + ", ".join(found))


def main() -> None:
    text = entry_text()
    validate(text)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text + "\n")
    # Read it back the way the sealed scorer will: raw bytes that
    # must decode as UTF-8 and hold the same single line.
    with open(OUTPUT_PATH, "rb") as fh:
        written = fh.read().decode("utf-8").rstrip("\n")
    if written != text:
        raise ValueError("written entry does not match the validated rule")
    validate(written)
    print(text)
    print(f"wrote {len(text)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
