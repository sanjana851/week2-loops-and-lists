"""Task 3: Guess the Number Game Using a While Loop & Random Module."""

import random

secret_number = random.randint(1, 100)
tries = 0
max_tries = 7

print("I'm thinking of a number between 1 and 100.")
print(f"You have {max_tries} tries to guess it (or enter 0 to quit).")

while tries < max_tries:
    guess = int(input("\nEnter your guess: "))

    if guess == 0:
        print(f"Game stopped. The number was {secret_number}.")
        break

    tries += 1

    if guess > secret_number:
        print(f"Too high! ({max_tries - tries} tries left)")
    elif guess < secret_number:
        print(f"Too low! ({max_tries - tries} tries left)")
    else:
        print(f"Correct! You guessed it in {tries} {'try' if tries == 1 else 'tries'}.")
        break
else:
    print(f"\nGame over! You ran out of tries. The number was {secret_number}.")
