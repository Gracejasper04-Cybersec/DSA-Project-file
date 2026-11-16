import hashlib

target_hash = input("Enter hash: ")

wordlist = ["admin", "password", "123456", "welcome"]

for word in wordlist:
    if hashlib.sha256(word.encode()).hexdigest() == target_hash:
        print("Password Found:", word)
        break
else:
    print("Not Found")
