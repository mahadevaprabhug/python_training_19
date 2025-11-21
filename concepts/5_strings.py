"""
Strings:
        - We already have option to store text data like name, email-id,
        address, word sentence, paragraphs etc
        - Automatically index number will be assigned all characters
"""
print("Strings PART-1")
print("Store Values")
print("-"*20)
# ---------------

a = 'PERSON'
b = "PERSON'S"
c = """PERSON'S HEIGHT IS XYZ" (" represents inch)"""
d = '''PERSON'S HEIGHT IS XYZ" (" represents inch)'''
e = 'PERSON\'S'

print(a, b, c, d, e, sep='\n')
# default sep is "ONE-SPACE", which means, after each value put ONE-SPACE
# Now, sep="\n", so after each value put one \n

print("#"*40, end="\n\n") # end: after printing all values, at the end put TWO \n. default value of end is ONE \n.
############################

print("Strings PART-2")
print("Store Values")
print("-"*20)
# ---------------

a = "C:\newfolder\test.py"
# inside string, by default, few characters with \ will be used for special purpose.
# Example: \n is used to put newline, \t is used to put tab-space

b = r"C:\newfolder\test.py"
# r -> raw -> raw string -> No special meaning for the charactes coming after \

c = repr(a) # Converting  non-raw string to raw-string

print(a, b, c, sep='\n')

print("#"*40, end="\n\n") # end: after printing all values, at the end put TWO \n. default value of end is ONE \n.
############################

print("Strings PART-3")
print("Store Values")
print("-"*20)
# ---------------

x = 10
y = 20

my_string = f"Value of x is {x} and value of y is {y}"
# f-> format -> It replaces {variable name} with value
print(my_string)

print("#"*40, end="\n\n") # end: after printing all values, at the end put TWO \n. default value of end is ONE \n.
############################

print("Strings PART-4")
print("Indexes: Each character will be assigned a unique index")
print("Using index, we can do 4 things")
print("1-thing we can do with that index number is: We can access individual character by index")
print("-"*20)
# ---------------

my_string = "WEL COME"
print("my_string:", my_string, end='\n\n')

# Refer example-1 in 6_strings.xlsx

print("Access 0th character using positive index number:", my_string[0])
print("Access 0th character using negative index number:", my_string[-8])

# print("Access 100th character using positive index number:", my_string[100]) # Error

print("#"*40, end="\n\n")
############################

print("Strings PART-5")
print("Indexes: Each character will be assigned a unique index")
print("Using index, we can do 4 things")
print("2nd thing, we can do with that index number is: We can get substring")
print("-"*20)
# ---------------

my_string = "WEL COME"
print("my_string:", my_string, end='\n\n')

# Refer example-2 in 6_strings.xlsx

print("sub string from index-1 to 6 using positive index number:", my_string[1:6])
print("sub string from index-1 to 6 using negative index number:", my_string[-7:-2])
print("sub string from index-1 to 6 using positive/negative index number:", my_string[-7:6])
print("sub string from index-1 to 6 using positive/negative index number:", my_string[1:-2], end='\n\n')
# While getting substring, character at end index will be excluded.
# so, in above example, upto index-5 only we will get, if we want character at index-6 also
#   then we need to specify 7 as end index


print("sub string from index-1 to END using positive index number:", my_string[1:])
print("sub string from index-1 to END using negative index number:", my_string[-7:], end='\n\n')

print("sub string from BEGINNING to index-6 using positive index number:", my_string[:6])
print("sub string from BEGINNING to index-6 using negative index number:", my_string[:-2], end='\n\n')

print("#"*40, end="\n\n")
############################

print("Strings PART-6")
print("Indexes: Each character will be assigned a unique index")
print("Using index, we can do 4 things")
print("3rd thing, we can do with that index number is: We can skip characters while getting substring")
print("-"*20)
# ---------------

my_string = "WEL COME"
print("my_string:", my_string, end='\n\n')

# Refer example-3 in 6_strings.xlsx
print("sub string from index-1 to 6 using positive index number with default step value=1:", my_string[1:6])
print("sub string from index-1 to 6 using negative index number with default step value=1:", my_string[-7:-2], end="\n\n")
# step value = 1, which means, from index 1 to 6, give me every character
# where character at start index is included and character at end index is excluded

print("sub string from index-1 to 6 using positive index number with step value=1:", my_string[1:6:1])
print("sub string from index-1 to 6 using negative index number with step value=1:", my_string[-7:-2:1], end="\n\n")
# step value = 1, which means, from index 1 to 6, give me every character
# where character at start index is included and character at end index is excluded

print("sub string from index-1 to 6 using positive index number with step value=2:", my_string[1:6:2])
print("sub string from index-1 to 6 using negative index number with step value=2:", my_string[-7:-2:2], end="\n\n")
# step value = 2, which means, from index 1 to 6, give me every 2nd character
# where character at start index is included and character at end index is excluded

print("sub string from index-1 to 6 using positive index number with step value=3:", my_string[1:6:3])
print("sub string from index-1 to 6 using negative index number with step value=3:", my_string[-7:-2:3], end="\n\n")
# step value = 3, which means, from index 1 to 6, give me every 3rd character
# where character at start index is included and character at end index is excluded

print("#"*40, end="\n\n")
############################

print("Strings PART-7")
print("Indexes: Each character will be assigned a unique index")
print("Using index, we can do 4 things")
print("4th thing, we can do with that index number is: We can traverse in reverse order")
print("-"*20)
# ---------------

my_string = "WEL COME"
print("my_string:", my_string, end='\n\n')

# Refer example-4 in 6_strings.xlsx

# Example to understand the steps for reverse order
#
# Example: index - 6 to 1 in reverse order
#
# Mandatary steps:
#
# Step-1: 100% start index should be 6
# Step-2: 100% end index should be 1
# Step-3: 100% step value should be negative. Here it is -1
#
# IMPORTANT: If we miss any one step then we will not get output instead we will get empty string.

print("Sub string from index-6 to 1 using positive index number with step value = -1:", my_string[6:1:-1])
print("Sub string from index-6 to 1 using negative index number with step value = -1:", my_string[-2:-7:-1], end="\n\n")
# step value = -1, which means, from index 6 to 1, give me every character in reverse direction
# where character at start index i.e, 6 is included and character at end index i.e, 1 is excluded

print("Sub string from index-6 to 1 using positive index number with step value = -2:", my_string[6:1:-2])
print("Sub string from index-6 to 1 using negative index number with step value = -2:", my_string[-2:-7:-2], end="\n\n")
# step value = -2, which means, from index 6 to 1, give me every 2nd character in reverse direction
# where character at start index i.e, 6 is included and character at end index i.e, 1 is excluded

print("Sub string from index-6 to 1 using positive index number with step value = -3:", my_string[6:1:-3])
print("Sub string from index-6 to 1 using negative index number with step value = -3:", my_string[-2:-7:-3], end="\n\n")
# step value = -3, which means, from index 6 to 1, give me every 3rd character in reverse direction
# where character at start index i.e, 6 is included and character at end index i.e, 1 is excluded

print("#"*40, end="\n\n")
############################

print("Strings PART-8")
print("List of methods presents inside the class 'str' :")
print("-"*20)
# ---------------

print(dir(str))

print("#"*40, end="\n\n")
############################


print("Strings PART-9")
print("Create object_1 in the memory location")
print("-"*20)
# ---------------

object_1 = "Hello"

print("#"*40, end="\n\n")
############################


print("Strings PART-10")
print("print DATA present inside object_1")
print("-"*20)
# ---------------

print(object_1)

print("#"*40, end="\n\n")
############################


print("Strings PART-11")
print("print METHODS present inside object_1")
print("-"*20)
# ---------------

print(dir(object_1))

print("#"*40, end="\n\n")
############################

print("Strings PART-12")
print("Create object_2 in the memory location")
print("-"*20)
# ---------------

object_2 = "Hi"

print("#"*40, end="\n\n")
############################


print("Strings PART-13")
print("print DATA present inside object_2")
print("-"*20)
# ---------------

print(object_2)

print("#"*40, end="\n\n")
############################


print("Strings PART-14")
print("print METHODS present inside object_2")
print("-"*20)
# ---------------

print(dir(object_2))

print("#"*40, end="\n\n")
############################

print("Strings PART-15")
print("Learning 'capitalize()' method")
print("-"*20)
# ---------------

my_string = "WEL COME"
print("my_string:", my_string, end='\n\n')

capitalized_string = my_string.capitalize()
print("capitalized_string:", capitalized_string, end='\n\n')

print("#"*40, end="\n\n")
############################
