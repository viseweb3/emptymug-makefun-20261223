"""The empty mug texts its owner at 3 p.m.: refill, or solidarity.

One coffee ring, one memory of 9 a.m., and a water bottle waiting
to be organized. The owner has been warned, politely, by text.
"""

import os

MUG_TEXTS = (
    "hi, it's your mug. 3 p.m., bone dry, down to one coffee ring "
    "and the memory of 9 a.m. refill me before I unionize with "
    "your water bottle."
)
LIMIT = 160


def check_the_text(text):
    assert 1 <= len(text) <= LIMIT, len(text)
    assert "\n" not in text, "one text, one line"
    assert text.startswith("hi, it's your mug."), "mug voice first"
    assert "3 p.m." in text, "the afternoon hour must show"
    assert "refill me" in text, "the begging must be explicit"


def send_the_text():
    check_the_text(MUG_TEXTS)
    desk = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(desk, exist_ok=True)
    path = os.path.join(desk, "entry.txt")
    with open(path, "w", encoding="utf-8") as note:
        note.write(MUG_TEXTS)


if __name__ == "__main__":
    send_the_text()
