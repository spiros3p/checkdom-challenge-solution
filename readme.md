# CheckDOM solution

`tokenizer` in `main.py` scans the input for `<...>` and keeps only `i`, `b`, `em`, `div`, and `p`. It marks a tag as closing when it starts with `/`.

`isCorrectOrder` pushes openers on a stack. A matching closer pops one. Zero mismatches returns `"true"`. One mismatch, with the stack empty at the end, returns the popped opener name. Anything else returns `"false"`.

Run `python3 main.py` for the 16 built-in cases.

## Likely failures

- The tokenizer accepts only exact lowercase tags. Tags with attributes, spaces, or uppercase letters are skipped, and a trailing `<` raises `IndexError`.
- The one mismatch check runs before the stray closer flag. `</b></p><p></i>` returns `"p"` instead of `"false"`.
