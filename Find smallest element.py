arr = [23, 11, 45, 67, 3]

smallest = arr[0]

for num in arr:
    if num < smallest:
        smallest = num

print("Smallest:", smallest)
