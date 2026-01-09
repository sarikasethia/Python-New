# Write a program (using functions!) that asks the user for a long string containing multiple words. 
# Print back to the user the same string, except with the words in backwards order. For example, say I type the string:

#   My name is Michele
# Then I would see the string:

#   Michele is name My
# shown back to me.



####### SPLIT 

# string = input("Enter a long string containing multiple words : ")
# def Reverse():
#     result = string.split()
#     return result

# print(Reverse())



string = input("Enter a long string containing multiple words : ")
def Reverse(string):
    R = string.split()
    R.reverse()
    return " ".join(R)
print(Reverse(string))




# string = input("Enter a long string containing multiple words : ")
# def Reverse(string):
#     R = string.split()
#     return " ".join(R[::-1])

# print(Reverse(string))