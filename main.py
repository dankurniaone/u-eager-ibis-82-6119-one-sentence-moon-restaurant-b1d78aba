"""One-sentence Moon restaurant review.

Writes the review to /output/entry.txt (or to the path given as the
first argument, or under $MAKEFUN_OUTPUT_DIR when set). Stdlib only,
no network, no stdin reads.
"""

import os
import sys

REVIEW = (
    "Two stars: the regolith risotto had the texture of a car park, "
    "the sommelier paired it with vacuum, and the only flavour on "
    "the menu was the $14,000 surcharge for breathing."
)


def output_path(argv):
    if len(argv) > 1 and argv[1]:
        return argv[1]
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(out_dir, "entry.txt")


def main(argv):
    # Enforce the competition gate before writing: UTF-8 text of
    # 1 to 240 characters, one sentence, not only white space.
    text = REVIEW.strip()
    assert 1 <= len(REVIEW) <= 240, f"entry is {len(REVIEW)} chars"
    assert text and not text.isspace()
    assert text.count(".") == 1 and text.endswith(".")
    path = output_path(argv)
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(REVIEW)
    print(f"wrote {len(REVIEW)} chars to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
