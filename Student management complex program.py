# Student Management System

students = {}


def add_student():
    roll_no = input("Enter Roll Number: ")

    if roll_no in students:
        print("Student already exists!")
        return

    name = input("Enter Student Name: ")
    age = int(input("Enter Age: "))
    marks = float(input("Enter Marks: "))

    students[roll_no] = {
        "Name": name,
        "Age": age,
        "Marks": marks
    }

    print("Student Added Successfully!")


def view_students():
    if not students:
        print("No students found.")
        return

    print("\n----- Student Records -----")

    for roll_no, details in students.items():
        print(f"""
Roll No : {roll_no}
Name    : {details['Name']}
Age     : {details['Age']}
Marks   : {details['Marks']}
-----------------------------
""")


def search_student():
    roll_no = input("Enter Roll Number to Search: ")

    if roll_no in students:
        student = students[roll_no]

        print("\nStudent Found")
        print("Roll No:", roll_no)
        print("Name:", student["Name"])
        print("Age:", student["Age"])
        print("Marks:", student["Marks"])
    else:
        print("Student Not Found!")


def update_student():
    roll_no = input("Enter Roll Number to Update: ")

    if roll_no not in students:
        print("Student Not Found!")
        return

    print("\nEnter New Details")

    name = input("New Name: ")
    age = int(input("New Age: "))
    marks = float(input("New Marks: "))

    students[roll_no] = {
        "Name": name,
        "Age": age,
        "Marks": marks
    }

    print("Student Updated Successfully!")


def delete_student():
    roll_no = input("Enter Roll Number to Delete: ")

    if roll_no in students:
        del students[roll_no]
        print("Student Deleted Successfully!")
    else:
        print("Student Not Found!")


def calculate_average():
    if not students:
        print("No student records available.")
        return

    total = 0

    for student in students.values():
        total += student["Marks"]

    average = total / len(students)

    print(f"Average Marks: {average:.2f}")


def topper_student():
    if not students:
        print("No student records available.")
        return

    topper = max(students, key=lambda x: students[x]["Marks"])

    print("\nTopper Details")
    print("Roll No:", topper)
    print("Name:", students[topper]["Name"])
    print("Marks:", students[topper]["Marks"])


while True:
    print("""
========== STUDENT MANAGEMENT SYSTEM ==========

1. Add Student
2. View Students
3. Search Student
4. Update Student
5. Delete Student
6. Calculate Average Marks
7. Find Topper
8. Exit

===============================================
""")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_student()

    elif choice == "2":
        view_students()

    elif choice == "3":
        search_student()

    elif choice == "4":
        update_student()

    elif choice == "5":
        delete_student()

    elif choice == "6":
        calculate_average()

    elif choice == "7":
        topper_student()

    elif choice == "8":
        print("Thank you for using Student Management System!")
        break

    else:
        print("Invalid Choice! Please try again.")
