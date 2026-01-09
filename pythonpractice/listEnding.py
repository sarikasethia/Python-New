# Write a program that takes a list of numbers (for example, a = [5, 10, 15, 20, 25]) and makes a new list of only the
#  first and last elements of the given list. For practice, write this code inside a function.


a = [5, 10, 15, 20, 25]
b=[]

# def FirstLast():
#     for i in a:
#         if i == a[0] :
#             b.append(i)
#         elif i == a[-1]:
#             b.append(i)
#     return b
# print(FirstLast())



def FirstLast(a):
    return[a[0],a[-1]]
print(FirstLast(a))

