# Ask the user for a number and determine whether the number is prime or not. (For those who have forgotten, 
# a prime number is a number that has no divisors.). 

number = int(input('Enter a number: '))
a = [x for x in range(2, number) if number % x == 0]

def is_prime(n):
	if number > 1:
		if len(a) == 0:
			print('number is prime')
		else:
			print('number is NOT prime')
	else:
		print('number is NOT prime')
	
is_prime(number)

