# AI Debug Log

AI assistant used: Claude

Prompt used for every snippet: "This code throws an error / doesn't behave as expected. Can you identify and explain the issue and how to fix it?" The code and any error message were pasted after the prompt.

## Bug 1 – bug1.py
**AI Diagnosis**: The start index is computed as `len(items) - n + 1`, which is off by one. The slice skips one element, so the function returns n - 1 items instead of n.
**Suggested Fix**: Change the start index to `len(items) - n`.
**Alternative Fixes Tested**: `items[-n:]`. It also works, and it is safer when n is larger than the list, because `len(items) - n` becomes negative and slices from the wrong position.
**Result**: Both fixes work as expected for the test calls.

## Bug 2 – bug2.js
**AI Diagnosis**: Node reports `SyntaxError: missing ) after argument list`. The call `calculateAverage(scores;` is missing its closing parenthesis.
**Suggested Fix**: Write `calculateAverage(scores);`.
**Alternative Fixes Tested**: None.
**Result**: Fix works as expected. The output is "Aysel average: 90.00" and "Kamran average: 0.00".

## Bug 3 – bug3.c
**AI Diagnosis**: In C, `==` has higher precedence than `&`. So `n & 1 == 0` is evaluated as `n & (1 == 0)`, which is `n & 0` and always 0. The condition is always false, so every number is reported as odd.
**Suggested Fix**: Use the modulo operator: `n % 2 == 0`.
**Alternative Fixes Tested**: Adding parentheses, `(n & 1) == 0`.
**Result**: Both fixes work as expected. Even numbers are reported as even.

## Bug 4 – bug4.py
**AI Diagnosis**: The function raises `ValueError: invalid literal for int() with base 10: 'thirty'` for a non-numeric age. It would also raise `KeyError: 'age'` for the user without an "age" key. Neither case is handled.
**Suggested Fix**: Wrap the conversion in `try/except (KeyError, ValueError)` and skip invalid users.
**Alternative Fixes Tested**: None. Another option is to store `None` for invalid users instead of skipping them.
**Result**: Fix works as expected. The output is `{'Leyla': 25}`.

## Bug 5 – bug5.js
**AI Diagnosis**: The prices are strings. With `total += item.price`, JavaScript concatenates strings instead of adding numbers, so the result is a string like "012.501.2030".
**Suggested Fix**: Convert the price to a number: `total += Number(item.price)`.
**Alternative Fixes Tested**: `parseFloat(item.price)`.
**Result**: Both fixes return a number. The total is 43.7, as expected.
