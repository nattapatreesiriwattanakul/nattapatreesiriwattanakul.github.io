import random

number = random.randint(1,100)
attempts = 0

while True:
    guess = input("Enter a number (1-100): ")
    if not guess.isdigit():
        print("Please enter a number.")
        continue
    guess = int(guess)
    attempts += 1

    if guess < number:
        print("Too low, Try Again!")
    elif guess > number:
        print("Too high, Try Again!")
    else:
        print(f"Correct! You guessed in {attempts} tries")
        break   