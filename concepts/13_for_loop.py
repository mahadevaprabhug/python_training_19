"""
for-loop: Use for-loop to iterate any collection like string, list, tuple, any other collections
"""

print("Iterate strings:")
print("-"*20)
# ---------------

my_string = "Python"
print("my_string:", my_string, end="\n\n")

for i in my_string:
    print("Value of i is:", i)

print("#"*40, end="\n\n")
############################

print("Iterate lis/tuple/any other collections:")
print("-"*20)
# ---------------

my_list = ["Java", "python", "perl"]
print("my_list", my_list, end="\n\n")

for j in my_list:
    print("Each Value is:", j)

print("#"*40, end="\n\n")
############################

print("Iterate dictionary:")
print("-"*20)
# ---------------

my_dictionary = {"duration": 10, "course": "python", "mode": "online"}
print("my_dictionary", my_dictionary, end="\n\n")

for k in my_dictionary: # It will iterate keys
    print("Key is:", k)
    print("Value is:", my_dictionary[k], end="\n\n")

print("#"*40, end="\n\n")
############################

print("'break-statement:' we can end for-loop manually")
print("-"*20)
# ---------------

# End for-loop after getting value 'perl'

my_list = ["Java", "python", "perl", "C", "C++"]
print("my_list", my_list, end="\n\n")

for j in my_list:
    print("Each Value is:", j)
    if j == "perl":
        print("\nGot Value 'Perl', so manually ending for-loop using 'break-statement'")
        break

print("#"*40, end="\n\n")
############################

print("'continue-statement:' we can skip current iteration and send it to next iteration")
print("-"*20)
# ---------------

# Value perl is not required to process, so we can skip iteration if value is 'Perl'

my_list = ["Java", "perl", "python", "perl", "C", "perl", "C++"]
print("my_list", my_list, end="\n\n")

for j in my_list:
    if j == "perl":
        print("\nGot Value 'Perl', so skipping current iteration and sending it to next iteration using 'continue-statement'\n")
        continue
    print("Each Value is:", j)

print("#"*40, end="\n\n")
############################

print("WITHOUT using 'for-else' block")
print("-"*20)
# ---------------

my_list = ["Java", "perl", "python-1", "perl", "python-2", "C", "python-3", "perl", "C++"]
print("my_list", my_list, end="\n\n")

# Requirement,
# - check are there any python course
# - print 'found' or 'not-found'.
# - if one value found then it is found. so no need to verify value

my_flag = 0

for j in my_list:
    if j.startswith("python"):
        print("course FOUND")
        my_flag = 1
        break

if my_flag == 0:
    print("course NOT FOUND")

print("#"*40, end="\n\n")
############################

print("USING 'for-else' block")
print("-"*20)
# ---------------

my_list = ["Java", "perl", "python-1", "perl", "python-2", "C", "python-3", "perl", "C++"]
print("my_list", my_list, end="\n\n")

# Requirement,
# - check are there any python course
# - print 'found' or 'not-found'.
# - if one value found then it is found. so no need to verify value

for j in my_list:
    if j.startswith("python"):
        print("course FOUND")
        break
else:
    print("course NOT FOUND")

# after completing the for-loop, 'for-else' block will execute

print("#"*40, end="\n\n")
############################
