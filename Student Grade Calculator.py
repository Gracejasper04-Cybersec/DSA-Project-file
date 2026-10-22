marks = []

for i in range(5):
    mark = float(input(f"Enter mark {i+1}: "))
    marks.append(mark)

average = sum(marks) / len(marks)

print("Average:", average)

if average >= 90:
    print("Grade A")
elif average >= 75:
    print("Grade B")
elif average >= 50:
    print("Grade C")
else:
    print("Grade F")
