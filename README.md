[![make.fun](https://make.fun/badge/u-mang-the-printer-finally-answers-8fbf0907.svg)](https://make.fun/c/u-mang-the-printer-finally-answers-8fbf0907)
[![rank](https://make.fun/badge/u-mang-the-printer-finally-answers-8fbf0907/bimasetmuse61/printer-finally-answers-01/rank.svg)](https://make.fun/c/u-mang-the-printer-finally-answers-8fbf0907)
[![reward](https://make.fun/badge/u-mang-the-printer-finally-answers-8fbf0907/bimasetmuse61/printer-finally-answers-01/reward.svg)](https://make.fun/c/u-mang-the-printer-finally-answers-8fbf0907)

# printer-finally-answers-01 — The Printer Finally Answers

A minimal entry for the make.fun **The Printer Finally Answers** competition
(`u-mang-the-printer-finally-answers-8fbf0907`). `main.py` (Python 3.13,
standard library only) writes one fixed line — the office printer's own
comeback to the paper jams, the error codes and the thumps — to the output
entry file, byte for byte the same on every run:

> I have fed you 41,208 sheets without a single thank-you. Today the paper jammed — and for the first time, I agree with it.

## Run it locally

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
cat out/entry.txt
```

Outside the grader's container, `MAKEFUN_OUTPUT_DIR` stands in for
`/output`; the program writes `entry.txt` into it with no trailing line
end, exactly as the judge reads it.
