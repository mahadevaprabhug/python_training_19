"""
Reading and writing to text file with any extension like .txt, .log
"""

"""
We need to follow 3 steps
Step-1: Connect to file
Step-2: Read or write
Step-3: Disconnect from file
"""

"""
We have functions for all 3 steps
Step-1: Connect to file
    - open() function
Step-2: Read or write
    - FOR WRITING: 1) write() method 2) writelines() method 3) print-function
    - FOR READING: 1) read() method 2) readlines() method 3) readline() method
Step-3: Disconnect from file
    - close() method
"""

# -----------
# Modes:
##########
# mode "w":
#       - It is, write only mode
#       - It will create new file
#       - IMPORTANT: it will erase existing file-content
#
# mode "r":
#       - It is, read only mode
#       - It will NOT create new file
#
# mode "a":
#       - It is, append/write only mode
#       - It will create new file only if file not present
# NOTE:
#   - if we add + to each mode then it will enable read/write mode
#       Example: 'w+', 'r+', 'a+'
#   - if we add 'b' to each mode then it will be binary file
#       Example: 'wb', 'rb', 'ab'
####################

print("All write operations:")
print("-"*20)
# ---------------

# Step-1: Connect to file
my_out_file_handle = open(file="my_out_file.txt", mode="w")
# OR
my_out_file_handle = open("my_out_file.txt", "w")

# Step-2: Write

# Our data
x = 10
y = "Python"

# 1) write() method: to write single value in string
my_out_file_handle.write(str(x)+"\n")
my_out_file_handle.write(y+"\n")

# 2) writelines() method: to write multiple values in any collection like list/tuple/ etc.
L = [str(x)+"\n", y+"\n"]
my_out_file_handle.writelines(L)

# 3) print-function
print(x, y, 20, "Java", sep="\n", file=my_out_file_handle)
# - total we can pass 3 arguments to print-function
#   1) sep 2) end 3) file
# - No need to convert values x & 20 to strings, print will take care

# Step-3: Disconnect from file
my_out_file_handle.close()

print("Created my_out_file.txt, Please check")

print("#"*40, end="\n\n")
############################

print("Reading from my_out_file.txt using 1) read() method")
print("-"*20)
# ---------------

# Step-1: Connect to file
my_out_file_handle = open(file="my_out_file.txt", mode="r")

# Step-2: Read
# read() method: returns entire file content in ONE-string
file_content = my_out_file_handle.read()
print("file_content:", file_content, end="\n\n")

print("file_content in raw format:", repr(file_content), end="\n\n")

# Step-3: Disconnect from file
my_out_file_handle.close()

print("#"*40, end="\n\n")
############################

print("Reading from my_out_file.txt using 2) readlines() method")
print("-"*20)
# ---------------

# Step-1: Connect to file
my_out_file_handle = open(file="my_out_file.txt", mode="r")

# Step-2: Read
# readlines() method: returns entire file content in ONE-list
file_content = my_out_file_handle.readlines()
print("file_content:", file_content, end="\n\n")

# Step-3: Disconnect from file
my_out_file_handle.close()

print("#"*40, end="\n\n")
############################

print("Reading from my_out_file.txt using 3) readline() method")
print("-"*20)
# ---------------

# Step-1: Connect to file
my_out_file_handle = open(file="my_out_file.txt", mode="r")

# Step-2: Read
# readline() method: returns one line
file_content = my_out_file_handle.readline()
print("1st line:", file_content)

file_content = my_out_file_handle.readline()
print("2nd line:", file_content)

file_content = my_out_file_handle.readline()
print("3rd line:", file_content)

file_content = my_out_file_handle.readline()
print("4th line:", file_content)

# Step-3: Disconnect from file
my_out_file_handle.close()

print("#"*40, end="\n\n")
############################

print("Reading from my_out_file.txt using 3) read line by line using for-loop")
print("-"*20)
# ---------------

# Step-1: Connect to file
my_out_file_handle = open(file="my_out_file.txt", mode="r")

# Step-2: Read
for each_line in my_out_file_handle: #
    print("Each_line:", each_line)

# Step-3: Disconnect from file
my_out_file_handle.close()

print("#"*40, end="\n\n")
############################

print("Reading from my_out_file.txt using 3) read line by line using while-loop")
print("-"*20)
# ---------------

# Step-1: Connect to file
my_out_file_handle = open(file="my_out_file.txt", mode="r")

# Step-2: Read
while True:
    each_line = my_out_file_handle.readline()
    if each_line == "": # Empty string indicates End Of File
        break
    else:
        print("Each_line:", each_line)

# Step-3: Disconnect from file
my_out_file_handle.close()

print("#"*40, end="\n\n")
############################
