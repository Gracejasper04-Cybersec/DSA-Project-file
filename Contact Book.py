contacts = {}

while True:
    name = input("Name: ")
    phone = input("Phone: ")
    contacts[name] = phone

    choice = input("Add more? (y/n): ")
    if choice.lower() != 'y':
        break

print("\nSaved Contacts:")
for name, phone in contacts.items():
    print(name, ":", phone)
