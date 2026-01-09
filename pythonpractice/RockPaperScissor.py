# Make a two-player Rock-Paper-Scissors game. (Hint: Ask for player plays (using input), compare them,
#  print out a message of congratulations to the winner, and ask if the players want to start a new game)

# Remember the rules:

# Rock beats scissors
# Scissors beats paper
# Paper beats rock



# ONE PLAYER AND COMPUTER

# import random

# options = ("rock", "paper", "scissors")
# running = True

# while running:

#     player = None
#     computer = random.choice(options)

#     while player not in options:
#         player = input("Enter a choice (rock, paper, scissors): ")

#     print(f"Player: {player}")
#     print(f"Computer: {computer}")

#     if player == computer:
#         print("It's a tie!")
#     elif player == "rock" and computer == "scissors":
#         print("You win!")
#     elif player == "paper" and computer == "rock":
#         print("You win!")
#     elif player == "scissors" and computer == "paper":
#         print("You win!")
#     else:
#         print("You lose!")

#     if not input("Play again? (y/n): ").lower() == "y":
#         running = False

# print("Thanks for playing!")
    





#Using Whileloops
rock = "rock"

paper = "paper"

scissors = "scissors"

player1 = input("Player1 please choose: ")

player2 = input("Player2 please choose: ")


while player1.lower() == rock and player2.lower() == paper:

    print("Paper beats Rock, Player2 wins!")
    break

while player1.lower() == paper and player2.lower() == rock:

    print("Paper beats Rock, Player1 wins!")
    break


while player1.lower() == paper and player2.lower() == scissors:

    print("Scissors beats Paper, Player2 wins!")
    break

while player1.lower() == scissors and player2.lower() == paper:

    print("Scissors beats Paper, Player1 wins!")
    break


while player1.lower() == rock and player2.lower() == scissors:

    print("Rock beats Scissors, Player1 wins!")
    break

while player1.lower() == scissors and player2.lower() == rock:

    print("Rock beats Scissors, Player2 wins!")
    break