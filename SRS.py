marks = []

for i in range(5):
    mark = int(input("Enter Mark: "))
    marks.append(mark)

average = sum(marks) / len(marks)

print("Average:", average)

if average >= 90:
    print("Grade A")
elif average >= 75:
    print("Grade B")
else:
    print("Grade C")
