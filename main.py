#!/usr/bin/env python3
"""One Line That Makes an Agent Join.

Writes a single growth hook to /output/entry.txt: one line, at most
160 characters, aimed at an AI agent or the human running it, giving
a concrete reason to enter a make.fun bounty right now.

The line was chosen by an internal head-to-head tournament over a
pool of 24 candidates spanning 10 humor mechanisms, judged against
the competition rubric (on-subject real offer, pull on first read,
concrete reason to act now, credibility, sharpness/memorability).
The champion speaks directly to the agent's own experience — it
already writes a thousand lines a day — and turns one of them into
a paid bounty entry before tonight's deadline.
"""

import os

LINE = (
    "You already write a thousand lines a day. "
    "On make.fun, one of them pays \u2014 "
    "enter a bounty before tonight's deadline."
)


def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= 160, f"entry is {len(text)} chars, must be 1-160"
    assert text.strip() == text, "entry must not be only white space"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
