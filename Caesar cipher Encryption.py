text = input("Enter message: ")
shift = 3

encrypted = ""

for char in text:
    if char.isalpha():
        encrypted += chr(ord(char) + shift)
    else:
        encrypted += char

print("Encrypted:", encrypted)
