numbers = [10, 20, 30, 40, 50]
target = int(input("Enter number to search: "))

for i in range(len(numbers)):
    if numbers[i] == target:
        print("Found at index", i)
        break
else:
    print("Not Found")
