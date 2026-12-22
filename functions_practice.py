# Defines the welcome function
def welcome():
    print("Welcome, Jonathan! Let's play a game!")

# Calls the function   
#welcome()

# Defines the greet function with a parameter for the player's name
def greet_player(name):
    print(f"Good luck, {name}!")

# Calls the function
#greet_player("Jonathan")

# Defines the check attempts function with parameter of the number of
#  attempts
def check_attempts(attempts):
    return attempts * 2

# Calls the function in a variable 'result' then prints it
result = check_attempts(5)
#print(result)

def check_guess(guess, secret_number):
    if guess > secret_number:
        print("Too high!")
    elif guess < secret_number:
        print("Too low")
    else:
        print("You guessed correctly!")

check_guess(5,5)
check_guess(3,5)
check_guess(8,5)