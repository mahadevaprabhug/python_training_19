"""
Functions with variable arguments
1. Functions with variable POSITIONAL arguments
2. Functions with variable KEYWORD arguments
"""

print("1. Functions with variable POSITIONAL arguments")
print("-"*20)
# ---------------

# *a : variable positional arguments
def add_function(*a):
    print("Received all values passed to this function and keep all values in TUPLE:", a)


add_function()
add_function(10)
add_function(20, "Java", "Python", 30)

print("#"*40, end="\n\n")
############################

print("2. Functions with variable KEYWORD arguments")
print("-"*20)
# ---------------

# **a : is variable KEYWORD arguments
def employee_profile(**a):
    print("Received all both argument name & values passed to this function and keep all values in DICTIONARY:", a)

employee_profile()
employee_profile(name="emp-1")
employee_profile(name="emp-2", email="emp-2@someemail.com", phone="123456789")

print("#"*40, end="\n\n")
############################
