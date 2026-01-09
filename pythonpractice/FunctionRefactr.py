# One area of confusion for new coders is the concept of functions .
#  So in this exercise, we will be stretching our functions muscle by refactoring an existing code snippet into using functions.

# Here is the code snippet to refactor:

# print(" --- --- ---")
# print("|   |   |   |")
# print(" --- --- ---")
# print("|   |   |   |")
# print(" --- --- ---")
# print("|   |   |   |")
# print(" --- --- ---")

# Hint: Think about a way to refactor this using functions where generating an 8x8 or a 19x19 grid is a single change to a function call!


def print_verticals(grid_size):
	vertical_string = "|"
	for i in range(grid_size):
		vertical_string += "   |"
	print(vertical_string)

def print_horizontals(grid_size):
	horiz_string = ""
	for i in range(grid_size):
		horiz_string += " ---"
	print(horiz_string)



grid_size = 3
print_horizontals(grid_size)
for i in range(grid_size):
	print_verticals(grid_size)
	print_horizontals(grid_size)
	



# grid_size_x = 3
# grid_size_y = 5
# print_horizontals(grid_size_x)
# for i in range(grid_size_y):
# 	print_verticals(grid_size_x)
# 	print_horizontals(grid_size_x)







