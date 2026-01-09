# Ask the user for a string and print out whether this string is a palindrome or not. (A palindrome is a string that reads the 
# same forwards and backwards.)


string = input("enter a string: ")
string = str(string)
reverse = string[::-1]
if string==reverse:
    print("input string is palindrome ")
else:
    print("input string is not palindrome")


# def reverse(word):
# 	x = ''
# 	for i in range(len(word)):
# 		x += word[len(word)-1-i]
# 	return x

# word = input('give me a word:\n')
# x = reverse(word)
# if x == word:
# 	print('This is a Palindrome')
# else:
# 	print('This is NOT a Palindrome')