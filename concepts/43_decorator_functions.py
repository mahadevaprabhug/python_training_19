"""
Decorator: Function which uses decorator design pattern
"""
print("Function WITHOUT using decorator")
print("-"*20)
# ---------------

def add(a,b):
    print("Result is")
    print(a+b)
    print("End of the result")

def sub(a,b):
    print("Result is")
    print(a-b)
    print("End of the result")

add(10, 20)
sub(10, 20)

print("#"*40, end="\n\n")
############################

print("Function using decorator: PARTIAL IMPLEMENTATION")
print("-"*20)
# ---------------

def my_decorator(my_function):
    # def decorated_function(*args, **kwargs):
    def decorated_function(x,y):
        print("Result is")
        my_function(x,y)
        print("End of the result")
    return decorated_function


def add(a,b):
    print(a+b)

received_function = my_decorator(add)
# received_function will be having reference to decorated_function
received_function(10,20)

def sub(a,b):
    print(a-b)

received_function = my_decorator(sub)
# received_function will be having reference to decorated_function
received_function(10,20)

print("#"*40, end="\n\n")
############################

print("Function using decorator: FINAL IMPLEMENTATION")
print("-"*20)
# ---------------

def my_decorator(my_function):
    # def decorated_function(*args, **kwargs):
    def decorated_function(x,y):
        print("Result is")
        my_function(x,y)
        print("End of the result")
    return decorated_function

@my_decorator
def add(a,b):
    print(a+b)



add(10,20)

# @my_decorator will take care of executing below 2 steps
# received_function = my_decorator(add)
# received_function(10,20)

@my_decorator
def sub(a,b):
    print(a-b)

sub(10,20)

# @my_decorator will take care of executing below 2 steps
# received_function = my_decorator(sub)
# received_function(10,20)

print("#"*40, end="\n\n")
############################
