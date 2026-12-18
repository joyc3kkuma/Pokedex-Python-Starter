users = [
    {"name": "Alice", "role": "admin"},
    {"name": "Bob", "role": "user"},
    {"name": "Charlie", "role": "admin"},
    {"name": "David"},
    {"name": "Eve", "role": "moderator"}
]


""" for user in range():
    if "role" == "admin":
        print ("They are an admin") """

#correction
for user in users:
    try:
        if user["role"] == "admin":
            print(user)
    except KeyError:
        continue