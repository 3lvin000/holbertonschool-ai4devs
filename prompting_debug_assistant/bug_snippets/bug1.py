def last_n_items(items, n):
    """Return the last n items of a list."""
    if n <= 0:
        return []
    start = len(items) - n + 1
    return items[start:]


numbers = [10, 20, 30, 40, 50]

print(last_n_items(numbers, 2))  # expected: [40, 50]
print(last_n_items(numbers, 5))  # expected: [10, 20, 30, 40, 50]
print(last_n_items(numbers, 1))  # expected: [50]
print(last_n_items(numbers, 0))  # expected: []
