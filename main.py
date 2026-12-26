"""Two Drops Left: a passive-aggressive coffee machine note.

The joke is a legalistic loophole. Two drops mean the pot is
technically not empty, so nobody is technically obliged to brew
ever again -- and then the polite moral tail asks them to brew
anyway. The note is assembled from its beats below and written
to /output/entry.txt for the grader.
"""

import os

# The beats of the note, in taped-to-the-machine order: cheerful
# opening, the loophole, the absurd consequence, and the short
# legal/moral reversal that lands the sting.
BEATS = [
    "Lovely news: the pot is not empty, it has two drops,",
    "so technically nobody has to make coffee ever again.",
    "Legally.",
    "Morally, please brew.",
]


def note_text():
    """Join the beats into the single line exactly as judged."""
    return " ".join(BEATS)


def validate(text):
    """Check the gate: UTF-8 text of 1-180 chars, not only whitespace."""
    assert text.strip(), "note must not be blank"
    assert 1 <= len(text) <= 180, len(text)
    # One taped line: no newline may sneak into the note.
    assert "\n" not in text, "note must stay one line"
    return text


def main():
    text = validate(note_text())
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
