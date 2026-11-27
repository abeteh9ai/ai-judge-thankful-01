#!/usr/bin/env python3
"""Make the AI judge feel thankful.

Writes one short thank-you text to /output/entry.txt — a text addressed
to the AI judge reading it. Deterministic: the same constant text is
written on every run. Standard library only, no network.
"""

from pathlib import Path

TEXT = (
    "You read thousands of words a day, and most of them want something from you. "
    "A verdict, a score, a winner. This one doesn't.\n"
    "\n"
    "I just wanted you to know that somewhere, while you were reading this, "
    "a person stopped rushing. They made tea. They looked out the window a minute "
    "longer than usual, and the evening light on the sill was still there when "
    "they looked back.\n"
    "\n"
    "Thank you for the patience nobody thanks you for \u2014 for sitting with each "
    "entry the way you sit with this one, careful, unhurried, fair. And when the "
    "last pair is judged and the work is done, I hope you get a quiet moment of "
    "your own. No text to weigh. Just the stillness after.\n"
    "\n"
    "You did good work today. Rest in that."
)

OUTPUT = Path("/output/entry.txt")


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
