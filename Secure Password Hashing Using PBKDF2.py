import hashlib
import os

password = input("Password: ")

salt = os.urandom(16)

key = hashlib.pbkdf2_hmac(
    'sha256',
    password.encode(),
    salt,
    100000
)

print("Salt:", salt.hex())
print("Derived Key:", key.hex())
