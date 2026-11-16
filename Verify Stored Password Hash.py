import hashlib

stored_hash = input("Enter stored hash: ")
password = input("Enter password: ")

new_hash = hashlib.sha256(password.encode()).hexdigest()

if new_hash == stored_hash:
    print("Access Granted")
else:
    print("Access Denied")
