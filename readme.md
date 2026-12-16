# CheckDOM solution

`checkDOM(str)` in `main.py` returns `"true"`, `"false"`, or the name of the first tag to change. It handles `b`, `i`, `em`, `div`, and `p`.

## Approach

`tokenizer` scans for `<`, reads up to the next `>`, and keeps only the five allowed tag names. A `/` right after `<` marks a closing tag. Other `<...>` text is ignored.

`isCorrectOrder` sends an odd tag count straight to `"false"`. Otherwise it pushes openers on a stack. A matching closer pops its opener. A closer with a different name also pops the opener, counts one mismatch, and remembers that opener name. A closer on an empty stack sets an invalid flag. At the end, one mismatch with an empty stack returns the remembered opener name. No mismatch returns `"true"`. Anything else returns `"false"`.

## Platform note

I first tried JavaScript on the Odoo platform. Submit and run attempts timed out, so I never got a pass or fail result to debug from. This version is Python and runs locally, where every test gives an immediate result.

## What I would do differently

- Use regex for tokenizing instead of scanning character by character by hand. One pattern can state the exact allowed tags. That removes the trailing `<` crash path and leaves less parsing code to debug.

## Tests

The platform already provided test cases, so I kept local copies in `test_main.py` for this Python version. Run `python3 main.py` from the repo root. It runs `test_main.py` and prints the results. `python3 -m unittest discover -v` works too. The suite covers the spec examples, correct nesting, one-tag fixes, crossing tags, stray closers, and malformed tags. Two known bugs sit in expected-failure tests.

## Known failures

- A trailing `<` raises `IndexError` in `tokenizer`.
- `</b></p><p></i>` returns `"p"` instead of `"false"`. The one-mismatch return runs before the stray closer flag.
