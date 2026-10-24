expenses = []

while True:
    amount = input("Enter expense (or q to quit): ")

    if amount.lower() == "q":
        break

    expenses.append(float(amount))

print("Total Expenses:", sum(expenses))
