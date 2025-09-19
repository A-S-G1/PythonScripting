
# A sample command line Python script

import sys

# Get the length of list meaning the number of command line arguments
num = len(sys.argv)
print("The number of arguments are: ", num)

# Get the name of script
script = sys.argv[0]
print("The name of script file is: ", script)

# Get first, second arguments provided
print("First argument: ", sys.argv[1], " Second argument: ", sys.argv[2])

# Go through the list and output all 
for var in sys.argv:
    print(var)


