source = input("Source File: ")
destination = input("Destination File: ")

with open(source, "r") as s:
    content = s.read()

with open(destination, "w") as d:
    d.write(content)

print("Copied Successfully")
