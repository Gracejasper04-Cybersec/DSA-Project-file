import hashlib

records = ["Alice", "Bob", "Charlie"]

for user in records:
    hash_value = hashlib.sha256(user.encode()).hexdigest()
    print(user, ":", hash_value)
