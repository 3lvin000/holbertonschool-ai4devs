def get_user_ages(users):
    """Return a dict mapping each user's name to their age as an int."""
    ages = {}
    for user in users:
        try:
            ages[user["name"]] = int(user["age"])
        except (KeyError, ValueError):
            continue
    return ages


users = [
    {"name": "Leyla", "age": "25"},
    {"name": "Orxan", "age": "thirty"},
    {"name": "Nigar"},
]

assert get_user_ages(users) == {"Leyla": 25}
assert get_user_ages([]) == {}
print(get_user_ages(users))
