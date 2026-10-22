import random

secret = random.randint(1, 20)

attempts = 5

while attempts > 0:
    guess = int(input("Guess the number: "))

    if guess == secret:
        print("Congratulations!")
        break
    elif guess < secret:
        print("Too low!")
    else:
        print("Too high!")

    attempts -= 1
    print("Attempts left:", attempts)

if attempts == 0:
    print("Game Over! Number was", secret)
