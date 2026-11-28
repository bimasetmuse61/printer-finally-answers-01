# printer-finally-answers-01 entry (Python 3.13, standard library only):
# writes one fixed line, the office printer's own comeback, to
# /output/entry.txt.
#
# Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for /output:
#   mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
#
# The gate takes UTF-8 text of 1 to 240 characters that is not only white
# space, and the judge reads exactly the bytes written, so the line is
# written with no trailing line end.

import os
from pathlib import Path

LINE = (
    "I have fed you 41,208 sheets without a single thank-you. "
    "Today the paper jammed \u2014 and for the first time, I agree with it."
)


def main() -> None:
    # The gate takes 1 to 240 characters: refuse to write a line that
    # could never be judged instead of shipping it silently.
    assert 1 <= len(LINE) <= 240, "entry must be 1-240 characters"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
