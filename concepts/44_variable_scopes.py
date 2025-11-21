"""
Variable Scopes

1. local scope
2. Enclosed Scope
3. Global Scope
4. Built-in Scope
"""

print("1. local scope")
print("-"*20)
# ---------------

def my_function():
    x = 100 # This variable is local variable, we CAN'T access outside the function
    print("Value of x is", x)

my_function()

print("#"*40, end="\n\n")
############################

print("2. Enclosed Scope")
print("-"*20)
# ---------------

def my_function():
    x = 100 # Enclosed Scope, Nested function can access
    def my_nested_function():
        nonlocal x # Enclosed scope, point to outer function variable
        print("Value of x is", x)
    my_nested_function()

my_function()

print("#"*40, end="\n\n")
############################


print("3. Global Scope")
print("-"*20)
# ---------------

y = 100
def my_function():
    global y
    print("Value of y is", y)

my_function()

print("#"*40, end="\n\n")
############################

# ---------------
# Builtins: If the variable which we are accessing is not present in
#   local or enclosed or global then it will check in 'builtins', if
#   not present in 'builtins' also then it throw error
# ---------------



