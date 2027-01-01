def last_n_items(items, n):
    """Return the last n items of a list."""
    if n <= 0:
        return []
    return items[-n:]


numbers = [10, 20, 30, 40, 50]

assert last_n_items(numbers, 2) == [40, 50]
assert last_n_items(numbers, 5) == [10, 20, 30, 40, 50]
assert last_n_items(numbers, 1) == [50]
assert last_n_items(numbers, 0) == []
assert last_n_items(numbers, 7) == [10, 20, 30, 40, 50]
print("bug1_fixed.py: all tests passed")
