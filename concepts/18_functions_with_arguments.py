"""
In this program, we will discuss
Case-2: How to pass values to variables present inside the function

3 ways to pass values to variables present inside the function

1-way: While calling the function, we can pass only values OR we can pass both argument name and value
    - CALLED, functions with POSITIONAL or KEYWORD arguments

2-way: While calling the function, we can RESTRICT to pass only values
    - CALLED, functions with only POSITIONAL arguments

3-way: While calling the function, we can RESTRICT to pass both argument name and value
    - CALLED, functions with only KEYWORD arguments
"""
print("""
1-way: While calling the function, we can pass only values OR we can pass both argument name and value
    - CALLED, functions with POSITIONAL or KEYWORD arguments
""")
print("-"*20)
# ---------------

# name, company are called POSITIONAL or KEYWORD arguments
def employee(name, company):
    return {"name": name, "company": company}

# OPTION-1: We can pass only values
received_value = employee("emp-1", "comp-1")
print("Received value:", received_value)

# OPTION-2: We can pass both argument and value
received_value = employee(name="emp-1", company="comp-1")
print("Received value:", received_value)

print("#"*40, end="\n\n")
############################

print("""
2-way: While calling the function, we can RESTRICT to pass only values
    - CALLED, functions with only POSITIONAL arguments
""")
print("-"*20)
# ---------------

# / -> is just a syntax to tell it is only positional arguments
# / -> not counted as an argument, so below function is having only 2 arguments
#       that is, name and company
# / -> So, we are not passing any values to /

# name, company are called only POSITIONAL arguments
def employee(name, company, /):
    return {"name": name, "company": company}

# OPTION-1: We can pass only values
received_value = employee("emp-1", "comp-1")
print("Received value:", received_value)

# OPTION-2 WILL NOT WORK HERE
# OPTION-2: We can pass both argument and value
# received_value = employee(name="emp-1", company="comp-1")
# print("Received value:", received_value)

print("#"*40, end="\n\n")
############################

print("""
3-way: While calling the function, we can RESTRICT to pass both argument name and value
    - CALLED, functions with only KEYWORD arguments
""")
print("-"*20)
# ---------------

# * -> is just a syntax to tell it is only keyword arguments
# * -> not counted as an argument, so below function is having only 2 arguments
#       that is, name and company
#*/ -> So, we are not passing any values to *

# name, company are called only KEYWORD arguments
def employee(*, name, company):
    return {"name": name, "company": company}

# OPTION-1 WILL NOT WORK HERE
# OPTION-1: We can pass only values
# received_value = employee("emp-1", "comp-1")
# print("Received value:", received_value)


# OPTION-2: We can pass both argument and value
received_value = employee(name="emp-1", company="comp-1")
print("Received value:", received_value)

print("#"*40, end="\n\n")
############################

