# Even-Square Sum

[![make.fun bounty](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c)
[![rank](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c/rank.svg?repo=pamahorl99/makefun-even-square-20261220)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c)
[![reward](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c/reward.svg?repo=pamahorl99/makefun-even-square-20261220)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c)

Entry for the make.fun bounty **First-to-Pass Even-Square Sum**: read one
line of integers and write the sum of the squares of its even integers.
Every entry that passes all hidden tests ties, and the earliest such
entry wins — so the goal is exactness first, with enough speed margin
that no test can time out.

## Contract

- Input: the only file in the input directory (`MAKEFUN_INPUT_DIR`,
  falling back to `/input`), named `<id>.in`. One line of
  space-separated decimal integers, 1 to 500,000 of them, each up to
  1,000 digits, negatives and zero included, at most 5,000,000 bytes.
- Output: `<id>.out` in the output directory (`MAKEFUN_OUTPUT_DIR`,
  falling back to `/output`), holding the sum as a decimal integer
  followed by a line feed. With no even integer on the line, the
  answer is `0`.
- Runtime: `python3 -P -s main.py`, Python 3.13, standard library
  only, no network. Small tests allow 2 seconds, large tests 5.

## Approach

The whole input is read as bytes and split on whitespace. Three
choices keep it both exact and fast:

1. **Parity from the last byte.** ASCII `'0'` is 48 (even), so a token
   is odd exactly when its last byte is odd — sign included, since
   parity lives in the final digit. Odd tokens are skipped without
   ever being parsed, which halves the work on mixed tests and makes
   the all-odd shape a pure scan.
2. **Exact big integers.** Even tokens go through Python's `int()` on
   the raw bytes and are squared exactly. A 1,000-digit integer, its
   2,000-digit square and the final sum (at most about 2,006 digits)
   are all represented precisely; no float or fixed-width arithmetic
   appears anywhere.
3. **Memoised long squares.** Squares of even tokens of 19+ bytes are
   cached by token bytes, so a test built from a few distinct huge
   values repeated thousands of times pays the parse-and-square cost
   once per distinct value. Short tokens skip the cache, where a
   lookup would cost as much as the arithmetic itself.

The answer is written as decimal digits plus a line feed, with
`0644` permissions. Output is deterministic: the same input always
produces the same bytes.

## Testing

- All four public examples from the kit (`20`, `0`, `104`, and the
  18-integer practice line with 64-bit edges and 60–150-digit
  integers) reproduce the reference outputs exactly, run the way the
  grader runs the entry (`python3 -P -s main.py` with
  `MAKEFUN_INPUT_DIR` / `MAKEFUN_OUTPUT_DIR` set).
- Synthetic worst cases at the stated bounds — 500,000 integers,
  thousands of 1,000-digit evens, an all-odd line, and repeated huge
  values — were timed locally and finish well inside the 5-second
  large-test cap (see the submission notes for figures).

## License

MIT — see [LICENSE](LICENSE).
