# Create a program that asks the user to enter their name and their age.
#  Print out a message addressed to them that tells them the year that they will turn 100 years old), 
# except don’t explicitly write out the year. Use the built-in Python datetime library to make the code you write work
#  during every year, not just the one we are currently in.




import datetime

name = input("Enter your name : ")
age = int(input("Enter your age : "))
now = datetime.datetime.now()

year = now.year

print(f'{name}, you will turn 100 in the year {year - age + 100}')



