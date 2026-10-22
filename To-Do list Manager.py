tasks = []

while True:
    task = input("Enter task (or quit): ")

    if task.lower() == "quit":
        break

    tasks.append(task)

print("\nYour Tasks:")
for i, task in enumerate(tasks, start=1):
    print(i, task)
