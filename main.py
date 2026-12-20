"""First-to-Pass Even-Square Sum.

Reads the single input file the grader mounts (``<id>.in`` in
``MAKEFUN_INPUT_DIR``, falling back to ``/input``) and writes the sum of
the squares of its even integers to ``<id>.out`` in
``MAKEFUN_OUTPUT_DIR`` (falling back to ``/output``).

The input is one line of space-separated decimal integers: 1 to
500,000 of them, each up to 1,000 digits, negatives and zero included.
Only even integers contribute; with none, the answer is 0.

Speed notes
-----------
* Parity is read from the token's last byte before any conversion:
  ASCII ``'0'`` is 48 (even), so a token is odd exactly when its last
  byte is odd.  Odd tokens -- about half of a typical test, and every
  token in the all-odd test -- never pay for a big-integer parse.
* Even tokens go through Python's exact ``int()`` on the raw bytes,
  so 1,000-digit values and their squares stay exact; no float or
  fixed-width arithmetic is involved anywhere.
* Squares of long even tokens are memoised by token bytes, which
  makes the repeated-values shape (a handful of distinct values
  repeated thousands of times) nearly free after the first sighting,
  while short tokens skip the cache lookup entirely.
"""

import os

# Tokens at least this long are worth memoising: parsing and squaring
# them costs far more than a dict lookup, whereas for short tokens the
# lookup would cost about as much as just doing the arithmetic.
_CACHE_MIN_LEN = 19


def solve(data):
    """Return the sum of squares of the even integers in ``data``.

    ``data`` is the raw input bytes: integers separated by whitespace
    (the spec says single spaces and a trailing line feed, but any
    whitespace layout is accepted).
    """
    total = 0
    cache = {}
    cache_get = cache.get
    for token in data.split():
        # Last-byte parity: odd tokens are ignored unparsed.  This
        # also handles negative odds correctly, since parity lives
        # in the final digit regardless of the sign.
        if token[-1] & 1:
            continue
        if len(token) >= _CACHE_MIN_LEN:
            square = cache_get(token)
            if square is None:
                value = int(token)
                square = value * value
                cache[token] = square
            total += square
        else:
            value = int(token)
            total += value * value
    return total


def main():
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"

    # The grader mounts exactly one input file; take it (preferring a
    # ``.in`` name if anything else is ever present) and mirror its
    # stem for the answer file.
    names = sorted(os.listdir(input_dir))
    inputs = [name for name in names if name.endswith(".in")] or names
    name = inputs[0]
    stem = name[:-3] if name.endswith(".in") else name

    with open(os.path.join(input_dir, name), "rb") as handle:
        data = handle.read()

    answer = solve(data)

    os.makedirs(output_dir, exist_ok=True)
    out_path = os.path.join(output_dir, stem + ".out")
    # Write via a fresh file with explicit 0644 permissions so the
    # grader can always read the answer back.
    fd = os.open(out_path, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    try:
        os.write(fd, str(answer).encode("ascii") + b"\n")
    finally:
        os.close(fd)
    os.chmod(out_path, 0o644)


if __name__ == "__main__":
    main()
