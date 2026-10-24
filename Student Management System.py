students = {}

while True:
    name = input("Student Name (or q to quit): ")

    if name.lower() == "q":
        break

    marks = int(input("Marks: "))

    students[name] = marks

print("\nStudent Records")

for name, marks in students.items():
    print(name, ":", marks)
