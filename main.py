"""The fridge light's 3 a.m. testimony, in one line.

Writes the line to entry.txt under MAKEFUN_OUTPUT_DIR (falling
back to /output) and echoes it to stdout. Deterministic: no
clock, no randomness, no network, same bytes every run.
"""

import os

TESTIMONY = (
    "3:07 a.m. again. He opened me, stared at the same leftover "
    "rice, closed me, then reopened me like the rice might have "
    "upgraded itself."
)


def testify() -> None:
    # File for graders reading the output dir, stdout for the rest.
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(TESTIMONY)
    print(TESTIMONY)


if __name__ == "__main__":
    testify()
