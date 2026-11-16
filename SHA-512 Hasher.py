import hashlib

message = input("Enter message: ")

hash_result = hashlib.sha512(message.encode()).hexdigest()

print(hash_result)
