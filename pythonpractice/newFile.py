

# I did it in a simpler way however I used some other code from the privious exercise.

import random

a = 'abcdefghijklmnopqrxtivwqyzABCDEFGHOJKLMNOPQRXTUVWXYZ1234567890!§$%&/()=?+#_-.,'
passlen = str(input('How many characters do you want your password to have? Do you want your password to be weak, middle or strong? '))

if passlen == 'weak':
    passlen = random.randint(4,6)
if passlen == 'middle':
    passlen = random.randint(7,10)
if passlen == 'strong':
    passlen = random.randint(11,20)

password = ''.join(random.sample(a,passlen))

print('Your password is:',password)