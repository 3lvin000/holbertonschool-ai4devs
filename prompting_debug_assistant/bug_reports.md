# Bug Reports

## Bug Report – bug1.py
- **File name**: bug1.py (fixed version: bug1_fixed.py)
- **Summary**: `last_n_items` returns one item fewer than requested. For example, `last_n_items([10, 20, 30, 40, 50], 2)` returns `[50]` instead of `[40, 50]`.
- **Root Cause**: Off-by-one error. The start index was computed as `len(items) - n + 1`, so the slice starts one position too late.
- **Resolution**:
  - AI suggestion: change the start index to `len(items) - n`.
  - Manual edit: I used the alternative `items[-n:]`, which is shorter and also handles the case where n is larger than the list.
  - Before: `start = len(items) - n + 1` followed by `items[start:]`
  - After: `items[-n:]`
- **Lesson Learned**: Always test edge cases with minimal and boundary input (n = 1, n = len(items), n = 0, n > len(items)).

## Bug Report – bug2.js
- **File name**: bug2.js (fixed version: bug2_fixed.js)
- **Summary**: The script does not run at all. Node stops with `SyntaxError: missing ) after argument list`.
- **Root Cause**: The call `calculateAverage(scores;` in `printReport` is missing its closing parenthesis.
- **Resolution**:
  - AI suggestion: add the missing parenthesis.
  - Manual edit: I also added assertions for `calculateAverage` to verify the function after the fix.
  - Before: `const avg = calculateAverage(scores;`
  - After: `const avg = calculateAverage(scores);`
- **Lesson Learned**: Read the error message and line number first. A syntax error is usually one missing character, and an editor with bracket matching catches it early.

## Bug Report – bug3.c
- **File name**: bug3.c (fixed version: bug3_fixed.c)
- **Summary**: `is_even` returns 0 for every number, so all numbers are printed as "odd".
- **Root Cause**: Operator precedence. In C, `==` binds tighter than `&`, so `n & 1 == 0` is evaluated as `n & (1 == 0)`, which is `n & 0` and always 0.
- **Resolution**:
  - AI suggestion: use the modulo operator, `n % 2 == 0`.
  - Alternative tested: `(n & 1) == 0`, which also works.
  - Manual edit: I added `assert` checks for 0, 2, 7 and -4.
  - Before: `if (n & 1 == 0)`
  - After: `if (n % 2 == 0)`
- **Lesson Learned**: When mixing bitwise and comparison operators, always use parentheses. A code that compiles without errors can still be logically wrong.

## Bug Report – bug4.py
- **File name**: bug4.py (fixed version: bug4_fixed.py)
- **Summary**: `get_user_ages` crashes on invalid input. The age "thirty" raises `ValueError`, and a user without an "age" key raises `KeyError`.
- **Root Cause**: The function assumes every user has a valid numeric "age" and does not handle bad data.
- **Resolution**:
  - AI suggestion: wrap the conversion in `try/except (KeyError, ValueError)` and skip invalid users.
  - Manual edit: I added assertions for the mixed list and for an empty list.
  - Before: `ages[user["name"]] = int(user["age"])`
  - After: the same line inside `try`, with `except (KeyError, ValueError): continue`
- **Lesson Learned**: Never trust external or user-provided data. Catch specific exceptions and decide explicitly what should happen to invalid records (skip, default value, or report).

## Bug Report – bug5.js
- **File name**: bug5.js (fixed version: bug5_fixed.js)
- **Summary**: `sumPrices` returns a string like "012.501.2030" instead of the number 43.7.
- **Root Cause**: The prices are strings, and `+=` on a string concatenates instead of adding numbers (JavaScript type coercion).
- **Resolution**:
  - AI suggestion: convert each price with `Number(item.price)`.
  - Alternative tested: `parseFloat(item.price)`, which gives the same result.
  - Manual edit: I compare the result with a small tolerance and print it with `toFixed(2)`, because floating point addition can give 43.699999999999996.
  - Before: `total += item.price;`
  - After: `total += Number(item.price);`
- **Lesson Learned**: In JavaScript, convert data types explicitly before arithmetic, and do not compare floating point numbers with exact equality.

## Summary
| Bug | File | Issue Type | Fix |
|-----|------|-----------|-----|
| 1 | bug1.py | Off-by-one | AI suggestion, with a small manual change |
| 2 | bug2.js | Syntax error | AI suggestion |
| 3 | bug3.c | Logical error (precedence) | AI suggestion |
| 4 | bug4.py | Runtime exception | AI suggestion, with manual tests |
| 5 | bug5.js | Misuse of data types | AI suggestion, with manual tolerance in the test |
