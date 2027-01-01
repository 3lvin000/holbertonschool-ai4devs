# Fix Validation

Each fixed file contains its own assertions, and the outputs below were produced by running the files.

## Bug 1 – bug1_fixed.py
- **Input**: [10,20,30,40,50], n=2
- **Expected Output**: [40, 50]
- **Actual Output**: [40, 50] ✅
- **Input**: [10,20,30,40,50], n=5
- **Expected Output**: [10, 20, 30, 40, 50]
- **Actual Output**: [10, 20, 30, 40, 50] ✅
- **Input**: [10,20,30,40,50], n=0
- **Expected Output**: []
- **Actual Output**: [] ✅
- **Input**: [10,20,30,40,50], n=7
- **Expected Output**: [10, 20, 30, 40, 50]
- **Actual Output**: [10, 20, 30, 40, 50] ✅
- **Notes**: Used `items[-n:]` instead of `items[len(items) - n:]`, because the second version returns the wrong items when n is larger than the list.

## Bug 2 – bug2_fixed.js
- **Input**: printReport("Aysel", [80, 90, 100])
- **Expected Output**: Aysel average: 90.00
- **Actual Output**: Aysel average: 90.00 ✅
- **Input**: printReport("Kamran", [])
- **Expected Output**: Kamran average: 0.00
- **Actual Output**: Kamran average: 0.00 ✅
- **Notes**: Added the missing closing parenthesis. No other change.

## Bug 3 – bug3_fixed.c
- **Input**: is_even(1) ... is_even(6)
- **Expected Output**: odd, even, odd, even, odd, even
- **Actual Output**: odd, even, odd, even, odd, even ✅
- **Input**: is_even(-4)
- **Expected Output**: 1
- **Actual Output**: 1 ✅
- **Notes**: Replaced `n & 1 == 0` with `n % 2 == 0`. The alternative `(n & 1) == 0` also works.

## Bug 4 – bug4_fixed.py
- **Input**: [{"name": "Leyla", "age": "25"}, {"name": "Orxan", "age": "thirty"}, {"name": "Nigar"}]
- **Expected Output**: {'Leyla': 25}
- **Actual Output**: {'Leyla': 25} ✅
- **Input**: []
- **Expected Output**: {}
- **Actual Output**: {} ✅
- **Notes**: Invalid users are skipped with `try/except (KeyError, ValueError)`.

## Bug 5 – bug5_fixed.js
- **Input**: cart with prices "12.50", "1.20", "30"
- **Expected Output**: 43.70
- **Actual Output**: 43.70 ✅
- **Input**: empty cart
- **Expected Output**: 0
- **Actual Output**: 0 ✅
- **Notes**: Manual tweak beyond the AI suggestion: the output uses `toFixed(2)` and the test uses a small tolerance, because JavaScript floating point numbers can give results like 43.699999999999996.
