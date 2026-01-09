# This exercise is Part 1 of 4 of the birthday data exercise series. The other exercises are: Part 2, Part 3, and Part 4.

# For this exercise, we will keep track of when our friend’s birthdays are, and be able to find that information based on their name.
#  Create a dictionary (in your file) of names and birthdays. When you run your program it should ask the user to enter a name, and
#  return the birthday of that person back to them. The interaction should look something like this:

# >>> Welcome to the birthday dictionary. We know the birthdays of:
# Albert Einstein
# Benjamin Franklin
# Ada Lovelace
# >>> Who's birthday do you want to look up?
# Benjamin Franklin
# >>> Benjamin Franklin's birthday is 01/17/1706.


Birthday_dictionary = {"Albert Einstein":'24/2/1958',
                       "Benjamin Franklin": '1/17/1706',
                       "Ada Lovelace":'26/4/1885'}

print('Welcome to the birthday dictionary. We know the birthdays of:')
for name in Birthday_dictionary:
    print(name)


print("who's birthday you want to know? : ")
name = input("Enter a name: ")
if name in Birthday_dictionary:
    print('{}\'s birthday is {}.'.format(name, Birthday_dictionary[name]))
else:
    print("this person's birthday is not mentioned in my dictionary .")



#####################################

# import time
# Birthdays ={
#     "Albert Einstein": "14/3/1889",
#     "Bill Gates": "28/10/1955",
#     "Steve Jobs": "24/2/1955",
# }
# print("Welcome to the Birthday game ! We have the birthdays to:")
# time.sleep(1)
# for x in Birthdays:
#     print(x)
#     time.sleep(0.7)
# choice= input("\nWho's birthday do you want to look up?")

# if choice in Birthdays:
#     print("The birthday of {} is: ".format(choice))
#     print(Birthdays[choice])