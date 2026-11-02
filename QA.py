questions = {
    "What is the capital of India? ": "Delhi",
    "Which language is used for AI? ": "Python",
    "2 + 2 = ? ": "4",
    "Who developed Python? ": "Guido"
}

score = 0

for question, answer in questions.items():
    user_answer = input(question)

    if user_answer.lower() == answer.lower():
        score += 1

print("\nFinal Score:", score, "/", len(questions))
