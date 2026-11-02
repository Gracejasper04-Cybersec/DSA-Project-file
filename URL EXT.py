import re

text = input("Enter Text: ")

urls = re.findall(r'https?://\S+', text)

print("URLs Found:")
for url in urls:
    print(url)
