# Write a program (function!) that takes a list and returns a new list that contains all the elements of the first list minus all 
# the duplicates.

# Extras:

# Write two different functions to do this - one using a loop and constructing a list, and another using sets.
# Go back and do Exercise 5 using sets, and write the solution for that in a different function.


# a = [1,4,2,1,2,6,7,8]
# a = list(set(a))
# print(a)


##### using loop

# a = [1,4,2,1,2,6,7,8]
# b=[]
# def RemoveDuplicates():
#     for i in a :
#         if i not in b:
#             b.append(i)
#     return b
# print(RemoveDuplicates())


##### using sets

a = [1,4,2,1,2,6,7,8]

def RemoveDuplicates(a):
    return (list(set(a)))

print(RemoveDuplicates(a))