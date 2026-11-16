import hashlib

password = input("Create Password: ")

stored_hash = hashlib.sha256(password.encode()).hexdigest()

print("Stored Hash:")
print(stored_hash)
