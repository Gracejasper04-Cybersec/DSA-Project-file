books = ["Python", "Java", "DBMS", "Cyber Security"]

while True:
    print("\n1. View Books")
    print("2. Borrow Book")
    print("3. Return Book")
    print("4. Exit")

    choice = input("Enter Choice: ")

    if choice == "1":
        for book in books:
            print(book)

    elif choice == "2":
        book = input("Enter Book Name: ")

        if book in books:
            books.remove(book)
            print("Book Borrowed Successfully")
        else:
            print("Book Not Available")

    elif choice == "3":
        book = input("Enter Book Name: ")
        books.append(book)
        print("Book Returned Successfully")

    elif choice == "4":
        break

    else:
        print("Invalid Choice")
