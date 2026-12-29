"""Count CSV fields per line by the brief's scanner.

The scanner walks a line with an in-quotes flag.  A double-quote toggles
the flag, except that a doubled double-quote while inside quotes is one
literal quote and leaves the flag on.  A comma while the flag is off is a
field boundary, so the field count is one plus the number of such commas.

Toggling twice for a doubled pair returns the flag to the same state the
literal-quote rule leaves it in, and no comma can stand between the two
quotes of the pair, so for counting boundary commas every double-quote
simply toggles the flag.  Splitting a line at its double-quotes therefore
gives pieces that alternate outside, inside, outside, ... and the answer
is one plus the commas in the outside (even-indexed) pieces.

Everything is done on bytes: only the ASCII comma (0x2C), double-quote
(0x22) and LF (0x0A) mean anything, and none of those byte values can
occur inside a multi-byte UTF-8 sequence, so other scripts, emoji, a
byte-order mark, NULs and separator characters pass through harmlessly.
Lines end at LF and nowhere else.
"""

import os


def solve(data):
    """Return the output bytes for the whole input file's bytes."""
    if not data:
        return b""
    lines = data.split(b"\n")
    if data.endswith(b"\n"):
        # The trailing LF ends the last line; no further line follows it.
        # (An empty last line is still kept: it is the empty piece before
        # this final one, e.g. b"a\n\n" -> [b"a", b"", b""] -> two lines.)
        lines.pop()
    out = []
    append = out.append
    # Short lines repeat a lot in the many-lines cases (empty lines above
    # all), so memoise their answers; long lines are counted directly and
    # never stored, which keeps the cache small.
    cache = {}
    cache_get = cache.get
    for line in lines:
        if len(line) <= 32:
            answer = cache_get(line)
            if answer is not None:
                append(answer)
                continue
        else:
            answer = None
        if b'"' not in line:
            total = 1 + line.count(b",")
        else:
            pieces = line.split(b'"')
            total = 1
            for index in range(0, len(pieces), 2):
                total += pieces[index].count(b",")
        answer = b"%d\n" % total
        if len(line) <= 32 and len(cache) < 65536:
            cache[line] = answer
        append(answer)
    return b"".join(out)


def main():
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    names = [name for name in os.listdir(input_dir) if name.endswith(".in")]
    names.sort()
    name = names[0]
    with open(os.path.join(input_dir, name), "rb") as handle:
        data = handle.read()
    result = solve(data)
    os.makedirs(output_dir, exist_ok=True)
    out_name = name[:-3] + ".out"
    with open(os.path.join(output_dir, out_name), "wb") as handle:
        handle.write(result)


if __name__ == "__main__":
    main()
