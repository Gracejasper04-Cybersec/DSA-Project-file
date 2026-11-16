def custom_hash(value):
    return value % 10

numbers = [11, 21, 31, 42, 52]

hashes = {}

for num in numbers:
    h = custom_hash(num)

    if h in hashes:
        print("Collision:", num, hashes[h])
    else:
        hashes[h] = num
