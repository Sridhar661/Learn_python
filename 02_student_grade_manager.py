import random

number = random.randint(1, 10)

while True:
    user_input = input("Guess a number between 1 to 10: ")

    try:
        guess = int(user_input)
    except ValueError:
        print("Invalid input. Please enter a whole number.")
        continue

    if guess < 1 or guess > 10:
        print("Out of range! Pick a number between 1 and 10.")
    elif guess == number:
        print("You won!")
        break
    elif guess > number:
        print("Too high")
    else:
        print("Too small")       