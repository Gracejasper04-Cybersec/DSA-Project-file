import hashlib

filename = input("Enter file path: ")

md5 = hashlib.md5()

with open(filename, "rb") as f:
    data = f.read()
    md5.update(data)

print("MD5:", md5.hexdigest())
