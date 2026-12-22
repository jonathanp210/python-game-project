# The random module
import random
import string

# Game greeting
print("Welcome to the Number Guessing Game!")
print('')

# User inputs their name
name = input("What is your name? ")
print('')

# The game greets the User
print(f"Hello {name}, it's nice to meet you!")
print('')

# This generates a random number between 1 and 20
secret_number = random.randint(1,20)

# Game attempts
attempts = 5

# Attempts used
guess_attempts = 0

# Initial value of guess
guess = 0

# MAIN GAME CODE

# While the guess is still wrong
while guess != secret_number and attempts > 0:
    # Get the player's guess
    guess = int(input(f"{name}, What's your guess? "))
    print('')
    guess_attempts += 1

    # If guess equals the secret number, game congratulates you
    if guess == secret_number:
        print("You got it! Congratulations!")

    # If guess is higher than the secret number, game will say it's too high
    elif guess > secret_number:
        print("Too high!")
        print('')
        attempts -= 1
        print(f"Attempts used: {guess_attempts}")
        print(f"Attempts remaining: {attempts}")
        print('')

    # If guess is lower than the secret number, game will say it's too low
    else:
        print("Too low!")
        print('')
        attempts -= 1
        print(f"Attempts used: {guess_attempts}")
        print(f"Attempts remaining: {attempts}")
        print('')

    # If guess equals secret number, game will say how many attempts it took to guess the number
    if guess == secret_number:
        unit = "attempt" if guess_attempts == 1 else "attempts"
        print(f"You guessed the number in {guess_attempts} {unit}!")
        print('')

# When all attempts are over, the game will be over
if guess != secret_number:
    print("GAME OVER")
    print(f"The secret number was: {secret_number}")
    print('')