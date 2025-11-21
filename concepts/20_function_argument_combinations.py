"""
We can combine all type of arguments in single function
BUT
we need to follow below order. If we not follow below order then we will get ERROR

Type of arguments:
1. positional arguments
2. keyword arguments
3. variable positional arguments
4. variable keyword arguments
"""

"""
Order we need to follow while combining all type of arguments

In function definition,

1st put all positional arguments IF ANY

then

put variable positional arguments IF ANY

then

put all keyword arguments IF ANY

then

put variable keyword arguments IF ANY
"""

# ---------------
# about 'keyword' arguments
##############
# In function definition,
#   - arguments which are coming after only "*" or "*var_argument" are treated as keyword arguments
############################

# ---------------
# About variable positional and variable keyword arguments
##############
# In function definition,
#   - We can specify variable positional arguments anywhere
#       BUT variable keyword argument should be the last argument
############################

print("All type of arguments in one function")
print("-"*20)
# ---------------

# a, b are positional arguments
# * c variable positional arguments
# d, e are keyword arguments
# **f -> variable keyword arguments
def add_function(a, b, *c, d, e, **f):
    result = a + b + sum(c) + d + e + sum(f.values())
    return result

add_result = add_function(10, 20, 30, 40, 50, d=60, e=70, x=80, y=90, z=100)
print(add_result)
# a = 10
# b = 20
# c = (30, 40, 50)
# d = 60
# e = 70
# f = {"x":80, "y":90, "z":100}

print("#"*40, end="\n\n")
############################

print("Only Unpacking:")
print("-"*20)
# ---------------

def add_function(a, b, c):
    print("Received :", a, b, c)

L = [10, 20, 30]
# 1-way to pass values: We manually see the list and type values like
add_function(L[0], L[1], L[2])

# 2-way: ShortCut: called UNPACKING
add_function(*L)
# - * L -> Is called UNPACKING
# - whole list will NOT be passed
# - only values will be passed like 1st value in list go to 1st argument, etc


print("#"*40, end="\n\n")
############################

print("Only Packing:")
print("-"*20)
# ---------------

def add_function(*a): # all the values will be stored here: PACKING
    print("Received :", a)


add_function(10)
add_function(20, 30)
add_function(30, 40, 50)

print("#"*40, end="\n\n")
############################


print("BOTH Packing and UNPACKING:")
print("-"*20)
# ---------------

def add_function(*a): # PACKING
    print("Received :", a)


L = [10, 20, 30]
add_function(*L) # UNPACKING

print("#"*40, end="\n\n")
############################
