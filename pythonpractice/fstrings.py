# (Create a program that asks the user to enter their name and their age. Print out a message addressed to them that tells
#  them the year that they will turn 100 years old), except use f-strings instead of the + operator to print the resulting output message.


name = input("Enter your name : ")
age = int(input("Enter your age : "))
year = 2025 - age + 100
print(f'{name} will turn 100 in the year {year}')