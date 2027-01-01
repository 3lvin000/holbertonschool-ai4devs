## Bug 1 – bug1.py
**Intended Behavior**: Return the last n items of a list.
**Issue Type**: Off-by-one error.
**Notes**: The start index is computed as `len(items) - n + 1`, so the function always returns one item fewer than requested.

## Bug 2 – bug2.js
**Intended Behavior**: Print the average score of a student, returning 0 for an empty list.
**Issue Type**: Syntax error.
**Notes**: The call `calculateAverage(scores;` is missing its closing parenthesis, so the script fails to parse.

## Bug 3 – bug3.c
**Intended Behavior**: Return 1 if a number is even and 0 otherwise.
**Issue Type**: Logical error (operator precedence).
**Notes**: `==` has higher precedence than `&`, so `n & 1 == 0` is evaluated as `n & (1 == 0)`, which is always false. Every number is reported as odd.

## Bug 4 – bug4.py
**Intended Behavior**: Build a dictionary mapping each user's name to their age as an integer.
**Issue Type**: Runtime exception.
**Notes**: A non-numeric age ("thirty") raises a `ValueError`, and a missing "age" key raises a `KeyError`. Neither case is handled.

## Bug 5 – bug5.js
**Intended Behavior**: Return the total price of all items in a cart.
**Issue Type**: Misuse of data types.
**Notes**: Prices are strings, so `+=` concatenates them instead of adding numbers. The result is a string such as "012.501.2030" instead of 43.7.
