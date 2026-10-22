password = input("Enter password: ")

if len(password) < 8:
    print("Weak Password")
elif any(char.isdigit() for char in password):
    print("Strong Password")
else:
    print("Medium Password")
