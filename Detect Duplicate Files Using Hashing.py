import hashlib

def file_hash(file_path):
    with open(file_path, 'rb') as f:
        return hashlib.md5(f.read()).hexdigest()

file1 = input("File 1: ")
file2 = input("File 2: ")

if file_hash(file1) == file_hash(file2):
    print("Duplicate Files")
else:
    print("Files are Different")
