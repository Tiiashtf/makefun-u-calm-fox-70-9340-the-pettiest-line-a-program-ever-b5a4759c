"""The pettiest line a program ever delivered — make.fun competition
u-calm-fox-70-9340-the-pettiest-line-a-program-ever-b5a4759c.

Writes one original line (140 characters at most) naming the
pettiest thing a piece of software has ever done to a person to
/output/entry.txt.

Deterministic, standard library only: no network, no files read
outside this repository, no randomness.
"""

import os

LINE = (
    "The app let me set a 64-character password, then silently "
    "cut it to 12 at login and locked me out for typing it right."
)

# The gate (RULES.txt): /output/entry.txt must be UTF-8 text of 1 to
# 140 characters, not only white space, and the entry must be one
# line and nothing else. Refuse to write a line that breaks any of
# these bounds instead of submitting an invalid entry.
MAX_CHARS = 140


def main() -> None:
    text = LINE.strip()
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"line is {len(text)} chars, must be 1-{MAX_CHARS}")
    if text != text.strip() or not text.strip():
        raise ValueError("line must not be only white space")
    if "\n" in text or "\r" in text:
        raise ValueError("line must be a single line")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
