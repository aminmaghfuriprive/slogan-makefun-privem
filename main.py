"""One-Line Slogan for make.fun — entry program (make.fun program/v1).

Writes the one-line slogan to <MAKEFUN_OUTPUT_DIR>/entry.txt
(default /output/entry.txt).

The slogan is a fixed string, 30 characters (gate: 1-140 characters,
one line), written with no trailing newline so the file is exactly the
slogan. No randomness, no clock, no network: the two grading runs write
identical bytes.
"""

import os

SLOGAN = "make.fun: build, battle, bank."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(SLOGAN)


if __name__ == "__main__":
    main()
