"""Cat's out-of-office reply, in one line.

The joke treats the cat like a coworker with an auto-reply:
the clean laundry is the office, sleep is the meeting,
and anything urgent gets knocked off the counter.
That order-of-receipt detail is the punchline, because
cats really do process the countertop one object at a time.
The program below simply writes the line to entry.txt,
after checking it fits the competition's character gate.
"""

import os

ENTRY = "Out of office until further notice: I am asleep on your clean laundry, and all urgent matters will be knocked off the counter in the order received."
MAX_CHARS = 200  # the gate accepts 1..200 characters


def entry_text():
    text = ENTRY.strip()
    assert 1 <= len(text) <= MAX_CHARS, "entry must fit the gate"
    return text


def main():
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
    except OSError:
        path = "entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(entry_text())


if __name__ == "__main__":
    main()
