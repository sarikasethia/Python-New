# Given a .txt file that has a list of a bunch of names, count how many of each name there are in the file,
# and print out the results to the screen.



filename = "test.txt"
names_in_file = {}

with open(filename, 'r') as f:
    line = f.readline().strip()
    while line:
        if line in names_in_file.keys():
            names_in_file[line] += 1
        else:
            names_in_file[line] = 1
        line = f.readline().strip()
            
print(names_in_file)


