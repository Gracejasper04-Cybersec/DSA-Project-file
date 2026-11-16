import hashlib

data = input("Enter data: ")

original_hash = hashlib.sha256(data.encode()).hexdigest()

modified_data = input("Re-enter data: ")

new_hash = hashlib.sha256(modified_data.encode()).hexdigest()

if original_hash == new_hash:
    print("Data Integrity Maintained")
else:
    print("Data Modified")
