"""One Sentence That Fixes Coding Agents.

Writes a single paste-ready system prompt line to /output/entry.txt.
Standard library only; the sentence is a fixed string, so every run
produces byte-identical output. The line targets the hallucinated-API
failure mode: verify the call against the real library first, and
confess instead of inventing when the check fails.
"""

import os

ENTRY = (
    "Before calling an unseen function, grep the installed library "
    "for its exact name; if it is not there, say so instead of "
    "inventing it."
)


def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
