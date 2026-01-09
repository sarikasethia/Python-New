# Create a program that asks the user to enter their name and their age. Print out a message addressed to them that tells them 
# the year that they will turn 100 years old.

name = input("Enter your name : " )
age = int(input("Enter your age : "))
year = 2025 - age + 100
print("your name is ",name)
print("you will turn 100 in the year " + str(year))

