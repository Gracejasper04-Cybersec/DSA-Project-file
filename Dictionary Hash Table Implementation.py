size = 10
hash_table = [[] for _ in range(size)]

def insert(key, value):
    index = hash(key) % size
    hash_table[index].append((key, value))

insert("Alice", 100)
insert("Bob", 200)

print(hash_table)
