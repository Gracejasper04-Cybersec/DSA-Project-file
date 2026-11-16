import hashlib

text = "CyberSecurity"

for i in range(5):
    text = hashlib.sha256(text.encode()).hexdigest()
    print(f"Round {i+1}: {text}")
