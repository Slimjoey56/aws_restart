"""Exercise 6: guess a random number between 1 and 10."""

import random

LOWEST, HIGHEST = 1, 10

print("Welcome to Guess the Number!")
print("The rules are simple. I will think of a number, and you will try to guess it.")

number = random.randint(LOWEST, HIGHEST)
is_guess_right = False

while not is_guess_right:
    guess = input(f"Guess a number between {LOWEST} and {HIGHEST}: ").strip()

    # Validate before converting, so typing a letter doesn't crash the game.
    if not guess.isdigit():
        print("Please enter a whole number.")
        continue

    if int(guess) == number:
        print(f"You guessed {guess}. That is correct! You win!")
        is_guess_right = True
    else:
        print(f"You guessed {guess}. Sorry, that isn't it. Try again.")
