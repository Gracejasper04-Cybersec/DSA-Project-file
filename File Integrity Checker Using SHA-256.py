import hashlib

filename = input("Enter file name: ")

sha256 = hashlib.sha256()

with open(filename, "rb") as file:
    while chunk := file.read(4096):
        sha256.update(chunk)

print("File Hash:", sha256.hexdigest())
