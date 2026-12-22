# The random module
import random

# Game greeting
print("Welcome to the Number Guessing Game!")

# User inputs their name
name = input("What is your name? ")

# The game greets the User
print(f"Hello {name}, it's nice to meet you!")

# This generates a random number between 1 and 20
secret_number = random.randint(1,20)

# Game attempts
attempts = 5

# Initial value of guess
guess = 0

# MAIN GAME CODE
# While the guess is still wrong
while guess != secret_number and attempts > 0:
    # The game asks the user what the secret number is as an integer
    guess = int(input(f"{name}, What is the secret number? "))
    # If guess equals the secret number, game congratulates you
    if guess == secret_number:
        print("You got it! Congratulations!")
    # If guess is higher than the secret number, game will say it's too high
    elif guess > secret_number:
        print("Too high!")
        attempts -= 1
        print(f"Attempts remaining: {attempts}")
    # If guess is lower than the secret number, game will say it's too low
    else:
        print("Too low!")
        attempts -= 1
        print(f"Attempts remaining: {attempts}")
# When all attempts are over, the game will be over
if guess != secret_number:
    print("GAME OVER")
    print(f"The secret number was: {secret_number}")