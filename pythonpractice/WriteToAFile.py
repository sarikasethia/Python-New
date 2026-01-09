with open("test.txt", "w") as open_file:
    open_file.write("""

hey sarika
how are you""")


######################################

with open("newFile.py", "w") as open_file:
    open_file.write("""

I did it in a simpler way however I used some other code from the privious exercise.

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

print('Your password is:',password)""")




###################################

# import requests
# from bs4 import BeautifulSoup
 
# base_url = 'http://www.nytimes.com'
# r = requests.get(base_url)
# soup = BeautifulSoup(r.text)

# filename = input("File to save to: ")

# with open(filename, 'w') as f:
#   for story_heading in soup.find_all(class_="story-heading"): 
#       if story_heading.a: 
#           f.write(story_heading.a.text.replace("\n", " ").strip())
#       else: 
#           f.write(story_heading.contents[0].strip())
         

# import requests
# from bs4 import BeautifulSoup

# base_url='http://www.nytimes.com'
# read=requests.get(base_url)
# soup=BeautifulSoup(read.text,"html.parser")
# find=soup.find_all('p')
# file_name=str(input("filename:"))
# open_file=open(file_name+".txt","w")
# for lines in find:
#     open_file.write(lines.get_text()+ "\n\n")
#     open_file=open(file_name+".txt","r")
#     print(open_file.read())



    



