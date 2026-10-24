stack = []

expression = input("Enter expression: ")

balanced = True

for char in expression:
    if char == "(":
        stack.append(char)

    elif char == ")":
        if not stack:
            balanced = False
            break
        stack.pop()

if balanced and not stack:
    print("Balanced")
else:
    print("Not Balanced")
