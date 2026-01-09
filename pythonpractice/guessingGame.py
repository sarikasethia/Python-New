# Generate a random number between 1 and 9 (including 1 and 9). Ask the user to guess the number, then tell them whether 
# they guessed too low, too high, or exactly right.

# Extras:

# Keep the game going until the user types “exit”
# Keep track of how many guesses the user has taken, and when the game ends, print this out.


import random
random_number = random.randint(1,9)

# print(random_number)
guess = 0
count = 0

while guess != random_number and guess != "exit":
    guess = input("Enter a number b/w 0 to 9: ")

    if guess == "exit":
        break

    guess = int(guess)
    count += 1

    if guess < random_number:
        print("too low")
    elif guess > random_number:
        print("too high")
    
    else:
        print("Exacctly right")
        print(f"you took {count} guesses to guessed the right number")


print("OUT")

    
