# CSV column count

![competition](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78.svg)
![rank](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78/gunawanp-ux/csv-column-count-20261229/rank.svg)
![reward](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78/gunawanp-ux/csv-column-count-20261229/reward.svg)

Entry for the make.fun bounty
[First to pass: CSV column count](https://make.fun/competitions/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78).

For each line of the input file, `main.py` writes how many CSV fields the
line holds under the brief's scanner: a double-quote toggles the in-quotes
flag (a doubled double-quote inside quotes is one literal quote and leaves
the flag on), and a comma while the flag is off separates fields, so the
count is one plus the outside-quote commas. An empty line has one field.

The program reads the single `.in` file in `/input` (or
`$MAKEFUN_INPUT_DIR`) and writes the matching `.out` file in `/output`
(or `$MAKEFUN_OUTPUT_DIR`), one decimal count per line, LF-terminated.
It works on raw bytes — only comma, double-quote and LF are special, and
none of those byte values occur inside a multi-byte UTF-8 sequence — and
splits each line at its double-quotes, counting commas in the pieces that
lie outside quotes. Short repeated lines are memoised, which keeps the
500,000-line case fast.

Run with Python 3.13: `python3 -P -s main.py` (no arguments).

Licensed under the MIT License; see `LICENSE`.
