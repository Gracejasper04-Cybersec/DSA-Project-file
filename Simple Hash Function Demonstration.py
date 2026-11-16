def simple_hash(text):
    return sum(ord(char) for char in text)

word = input("Enter word: ")
print("Hash Value:", simple_hash(word))
