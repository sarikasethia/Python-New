# Write a password generator in Python. Be creative with how you generate passwords - strong passwords have a mix of lowercase 
# letters, uppercase letters, numbers, and symbols. The passwords should be random, generating a new password every time the user 
# asks for a new password. Include your run-time code in a main method.


# Extra:

# Ask the user how strong they want their password to be. For weak passwords, pick a word or two from a list.

##########################################
# import random
# password = "abcdefghijklmnopqrstuvwxyz0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ~!@#$%^&*()?></\;:"
# passlen = 8
# p = "".join(random.sample(password, passlen))
# print(p)


############# using internal Python functions:

# import string
# import random

# def pw_gen(size = 8, chars=string.ascii_letters + string.digits + string.punctuation):
# 	return ''.join(random.choice(chars) for _ in range(size))

# print(pw_gen(int(input('How many characters in your password?: '))))


###################################

import random
import string

def create_psw(x):
    return ''.join([random.choice(string.ascii_lowercase + string.ascii_uppercase + string.punctuation[3:6] + string.digits) for i in range(x)])

choice = 0

while choice < 6 or choice > 12:

    choice = int(input("How strong do you want your password (6-12) "))

    if choice < 6:
        print("Please select an option between 6-12")
    elif choice > 12:
        print("Please select an option between 6-12")
    else:
        print(create_psw(choice))




##########################################
# import random

# a = 'abcdefghijklmnopqrxtivwqyzABCDEFGHOJKLMNOPQRXTUVWXYZ1234567890!§$%&/()=?+#_-.,'
# passlen = str(input('How many characters do you want your password to have? Do you want your password to be weak, middle or strong? '))

# if passlen == 'weak':
#     passlen = random.randint(4,6)
# if passlen == 'middle':
#     passlen = random.randint(7,10)
# if passlen == 'strong':
#     passlen = random.randint(11,20)

# password = ''.join(random.sample(a,passlen))

# print('Your password is:',password)