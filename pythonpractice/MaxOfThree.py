# Implement a function that takes as input three variables, and returns the largest of the three.
#  Do this without using the Python max() function!

# The goal of this exercise is to think about some internals that Python normally takes care of for us.
#  All you need is some variables and if statements!


##########################

# def Maximum():
#     a = int(input("Enter value of a : "))
#     b = int(input("Enter value of b : "))
#     c = int(input("Enter value of c : "))
#     result = max(a,b,c)
#     return result


# print(Maximum())



##########################

# def MaxOfThree(a,b,c):
#     if a > c and a > b :
#         return a
#     elif b > a and b > c :
#         return b
#     else:
#         return c
    
# print(MaxOfThree(3,6,2))


###########################

def max_of_three():
        
        a = int(input("Enter value of a : "))
        b = int(input("Enter value of b : "))
        c = int(input("Enter value of c : "))
     
        if a>b:
            #max_3=a
            if a>c:
                max_3=c
            else:
                max_3=a
        else:
            if b>c:
                max_3=b
            else:
                max_3=c
        return max_3

print(max_of_three())