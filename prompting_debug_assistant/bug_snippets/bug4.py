def get_user_ages(users):
    """Return a dict mapping each user's name to their age as an int."""
    ages = {}
    for user in users:
        ages[user["name"]] = int(user["age"])
    return ages


users = [
    {"name": "Leyla", "age": "25"},
    {"name": "Orxan", "age": "thirty"},
    {"name": "Nigar"},
]

print(get_user_ages(users))
