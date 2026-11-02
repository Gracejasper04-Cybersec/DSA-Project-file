contacts = {}

while True:
    print("\n1. Add Contact")
    print("2. View Contacts")
    print("3. Search Contact")
    print("4. Delete Contact")
    print("5. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        name = input("Enter Name: ")
        phone = input("Enter Phone Number: ")
        contacts[name] = phone
        print("Contact Added!")

    elif choice == "2":
        if contacts:
            for name, phone in contacts.items():
                print(f"{name} : {phone}")
        else:
            print("No Contacts Found!")

    elif choice == "3":
        name = input("Enter Name to Search: ")
        print(contacts.get(name, "Contact Not Found"))

    elif choice == "4":
        name = input("Enter Name to Delete: ")
        contacts.pop(name, None)
        print("Deleted Successfully!")

    elif choice == "5":
        break

    else:
        print("Invalid Choice")
