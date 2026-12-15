Done means an "Invoice and text utilities" CLI runs identically in Python (`python/app.py`) and Node.js (`javascript/app.js`) across all 44 shared test cases (`0` mismatches), with all real language differences documented and fixed step by step.

## What this does

Both `python/app.py` and `javascript/app.js` read `shared/test_cases.json` and run 11 utilities covering negative integer division/modulo, `.5` rounding, float formatting, string splitting, Unicode reversal, mixed-case/numeric sorting, date arithmetic, dictionary/object key ordering, truthiness, and `25!` big-integer factorials. `compare.py` runs both implementations side by side and checks every output.

## How to run it

From the repository root in Windows PowerShell (after cloning):

```powershell
cd Task_16_Convert_code_between_languages
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
pytest -v
node --test javascript/app.test.js
python compare.py
```

## Output evidence

- **First naive conversion comparison (30 matches, 14 mismatches):** [`docs/first_comparison.txt`](./docs/first_comparison.txt)
- **Language differences & fixes log:** [`docs/BEHAVIOUR_DIFFERENCES.md`](./docs/BEHAVIOUR_DIFFERENCES.md)
- **Final verified comparison (44/44 matches, 0 mismatches), `pytest`, and `node --test` output:** [`docs/output.txt`](./docs/output.txt)

## Language Pitfalls Found

| Area | Python Behaviour | Naive JavaScript Pitfall | Resolution |
| :--- | :--- | :--- | :--- |
| Negative `//` & `%` | Floor division (`-7 // 3 = -3`, `-7 % 3 = 2`) | Truncation (`Math.trunc(-7/3) = -2`, `-7 % 3 = -1`) | `Math.floor(a / b)` and `a - q * b` |
| `.5` Rounding | Round-half-to-even (`round(2.5) = 2`) | Round toward `+Infinity` (`Math.round(2.5) = 3`) | Custom banker's rounding helper |
| Whitespace `split()` | Strips outer whitespace, drops empty items | `split(/\s+/)` keeps leading/trailing `""` | `.trim()` + empty check |
| Unicode Emoji | Code-point length (`len("🚀ab") = 3`) | UTF-16 code units (`"🚀ab".length = 4`, lone surrogates on reverse) | `Array.from(text)` |
| Number Sorting | Numeric ascending (`[-5, 1, 2, 10, 20]`) | Lexicographic string sort (`[-5, 1, 10, 2, 20]`) | `.sort((a, b) => a - b)` |
| Numeric-Like Keys | Preserves insertion order (`["2", "1", "x"]`) | `{}` reorders integer keys first (`["1", "2", "x"]`) | `Map` instead of `{}` |
| Truthiness | `[]` and `{}` are `False` | `[]` and `{}` are `true` | Explicit empty array/object check |
| Big Integers (`25!`) | Arbitrary-precision `int` | `Number` overflows (`1.5511210043330986e+25`) | `BigInt` (`1n`) |

### Differences That Cannot Be Fully Removed

Even when helper functions align outputs on `shared/test_cases.json`, some structural differences between Python and JavaScript cannot be removed globally without changing the language itself. JavaScript's `JSON.parse` cannot distinguish `20.0` from `20` (both deserialize as `number`, whereas Python differentiates `float` and `int`), JS `BigInt` values cannot be serialized directly by `JSON.stringify` without converting to strings, plain `{}` objects still reorder integer-like keys when callers forget to use `Map`, and binary floating-point edge cases (`1.005`) behave slightly differently when formatting vs. rounding across runtimes.

## How I used AI

- The AI agent in **Antigravity** drafted `python/app.py`, `shared/test_cases.json`, the intentionally naive first-pass `javascript/app.js`, and `compare.py`.
- I ran `compare.py` to expose 14 real mismatches (and caught a real `UnicodeEncodeError` in `compare.py` caused by JS reversing UTF-16 surrogates into invalid lone surrogates), documented all differences in [`docs/BEHAVIOUR_DIFFERENCES.md`](./docs/BEHAVIOUR_DIFFERENCES.md), fixed each category in its own commit, and added `node --test` tests.

## Key decisions

- Chose Node.js built-in `node --test` + `assert/strict` so JavaScript tests require zero npm packages.
- Returned `big_factorial` as a string because JSON does not safely carry 26-digit integers in JavaScript `Number`.
- Kept `check_truthiness` as an explicit helper rather than trying to alter JS `if ([])` semantics globally.

## What I learned

<!-- Edit in your own words before submitting -->

- A direct line-by-line Python-to-JavaScript translation fails on 14 out of 44 edge cases even when basic syntax looks right.
- Naive `.split("").reverse().join("")` on emoji strings produces invalid lone UTF-16 surrogates that even crashed Python's UTF-8 `print()` inside `compare.py`.
- JavaScript objects reorder `"2"`, `"10"`, and `"1"` before `"b"` and `"x"`, so `Map` is required whenever insertion order matters.
- Python's arbitrary-precision integers hide overflow issues that appear immediately at `25!` in JavaScript `Number`.
- Running both runtimes against one shared JSON test suite proves parity far better than reading code by eye.

## One thing I would do differently next time

Add a grapheme-cluster test case (like family emojis or combining accents) alongside single-codepoint emojis to examine even deeper Unicode differences.

## Done Checklist

- [x] `node --version` verified (`v26.14.0`)
- [x] [`python/app.py`](./python/app.py) (11 utilities) and [`python/test_app.py`](./python/test_app.py) pass
- [x] [`shared/test_cases.json`](./shared/test_cases.json) contains 44 cases including invalid inputs
- [x] [`javascript/app.js`](./javascript/app.js) converted first as naive pass, compared in [`docs/first_comparison.txt`](./docs/first_comparison.txt) (14 mismatches), and fixed step by step to 0 mismatches
- [x] [`javascript/app.test.js`](./javascript/app.test.js) passes under `node --test`
- [x] [`docs/BEHAVIOUR_DIFFERENCES.md`](./docs/BEHAVIOUR_DIFFERENCES.md) and [`docs/output.txt`](./docs/output.txt) complete; fresh-clone check passes
