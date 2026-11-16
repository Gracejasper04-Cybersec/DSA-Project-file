import hashlib
import os

password = input("Enter Password: ")

salt = os.urandom(16)

hashed = hashlib.sha256(salt + password.encode()).hexdigest()

print("Salt:", salt.hex())
print("Hash:", hashed)
