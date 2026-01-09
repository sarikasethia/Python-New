# In a previous exercise, we’ve written a program that “knows” a number and asks a user to guess it.

# This time, we’re going to do exactly the opposite. You, the user, will have in your head a number between 0 and 100.
# The program will guess a number, and you, the user, will say whether it is too high, too low, or your number.

# At the end of this exchange, your program should print out how many guesses it took to get your number.

# As the writer of this program, you will have to choose how your program will strategically guess.
# A naive strategy can be to simply start the guessing at 1, and keep going (2, 3, 4, etc.) until you hit the number. 
# But that’s not an optimal guessing strategy. An alternate strategy might be to guess 50 (right in the middle of the range),
# and then increase / decrease by 1 as needed. After you’ve written the program, try to find the optimal strategy! (We’ll talk 
# about what is the optimal one next week with the solution.)


def guessing_game():

    """User thinks of a number between one and a value of the user's choice. The program will guess the number.
    The user will need to supply if the guess is too high, too low, or correct.
    """
high_range = int(input("What is the number range?\n1 to ..."))
low_range = 1
midpoint = int(high_range / 2)
guess_count = 0

while True:
    print(f"Is your number {midpoint}?\n1. Yes\n2. Too low\n3. Too high")
    guess = int(input())
    if guess == 1: # If the guess is correct
        print(f"I got it in {guess_count + 1} tries!")
        break
    elif guess == 2: # If the guess is too low
        guess_count += 1
        low_range = midpoint
        midpoint = low_range + int(((high_range - low_range) / 2))
    else: # if guess is too high
        guess_count += 1
        high_range = midpoint
        midpoint = low_range + int(((high_range - low_range) / 2))

print("Thanks for playing!")
