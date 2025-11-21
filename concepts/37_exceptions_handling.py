"""
Exceptions Handling:
"""
# print("WITHOUT Exceptions Handling:")
# print("-"*20)
# # ---------------
#
# a = 10
# b = 0
# result= a/b # PROGRAM WILL TERMINATE ABRUPTLY HERE
# print(result)
#
# print("#"*40, end="\n\n")
# ############################

print("Handling Exceptions")
print("-"*20)
# ---------------

# Total we got 4 bocks
# 1) try-block
# 2) except-block
# 3) else-block
# 4) finally-block

# Here we will discuss, only 2 blocks 1) try--block 2) except--block

try:
    pass
    # put all code here, which we want to monitor for error
    #
    # If any error occurrs in this block, PROGRAM WILL NOT TERMINATE
    #       Instead control will be passed to 'except'-block
    #
except:
    pass
    # In this block, write code to solve/action to take care when there is error
    #   in try-block

print("#"*40, end="\n\n")
############################

print("Handling Exceptions with example")
print("-"*20)
# ---------------

try:
    a = 10
    b = 0
    c = a/b
except:
    print("Reached 'except' block")
    print("Some error occurred in try-block")

print("#"*40, end="\n\n")
############################


# ---------------
# How exceptions handling works?
#############
# - If we want to handle exceptions using 'try-except' blocks
#   then We need to have exception classes for each and every error
#
# - If we DON'T have exception class for any error then that error
#   we CAN'T handle using try-except block. Program will terminate
#   abruptly even though code is present inside 'try-block'
#
# - Few exception classes are present in 'builtins' which we
#   can make use to handle those class type exceptions only.
#
# - default 'except'-block, knows all builtin exception classes
#   so, default 'except'-block can accept all errors present in builtins
#
# - when we are using libraries, while using that library, if we are getting error
#   then to handle those errors, library also provide exception-classes
#
# - Apart from this, any other error, we need to write 'Exception' class
#
# - We can specify class name in 'except'-block
############################

print("Specifying, class name in except block")
print("-"*20)
# ---------------

try:
    L = []
    print("100th value in list L is:", L[100]) # IndexError
except ZeroDivisionError: # This is 1-way to specify class-name
    print("This ZDE block")
except NameError as ne: # This is 2nd way to specify class-name where error message will be stored in 'ne'
    print("This is NE block")
except Exception as e:
    print("Reached 'except Exception' default block")
    print("Some error occurred in try-block")
    print("Message is:", e)

print("#"*40, end="\n\n")
############################

# ---------------
# about super class 'Exception' class
#############
# - 'Exception' is builtin class
# - 'Exception' class is super class for all exception classes
# - Any super exception class can accept subclass exception
#   So, in above block, 'except Exception' block can accept any type of
#   error which is present in builtins
############################

print("Total 4 blocks we have")
print("1) try-block 2) except-block 3) else-block 4) finally-block")
print("-"*20)
# ---------------

try:
    print("Opening file handle for writing")
    my_file_handle = open(file=r"D:\some\wrong\path.txt", mode="w")
except Exception as e:
    print("Here, we are handling file-open() related errors like file-not-found, permission error etc")
    print("Some error occurred in try-block")
    print("Message is:", e)
else:
    print("Reached 'else' block")
    my_file_handle.write("Hi")
    my_file_handle.write("Hello")
finally:
    print("Reached 'finally' block")
    try:
        print("closing file handle")
        my_file_handle.close()
    except Exception as e:
        print("Not able to close file handle. Because:", e)

print("#"*40, end="\n\n")
############################

# ---------------
# How 'else' block will work?
#############
# - if try 'success' then execute 'else-block'
# - if try 'failed' then execute 'except-block'
############################

# ---------------
# How 'finally' block will work?
#############
# if 'try' success/failed, BUT finally block will execute
# if 'except' success/failed, BUT finally block will execute
# if 'else' success/failed, BUT finally block will execute
#
# So, finally-block will always execute
############################

print("User Defined Exception Classes Example-1")
print("-"*20)
# ---------------

# Mandatory Step to create user defined exception class
# - Our class should be, subclass of 'Exception' class,
#   OR if some classes are already subclass of 'Exception' class,
#   then we can use that class as well

class MyError(Exception):
    pass

# So, above class is Empty class and valid exception class
# - valid exception class means, we can specify in the except-block
#   and 'except-block' will be able to understand/accept that error

x = 10
try:

    if x == 10:
        raise MyError("Here value of x is 10 so raising this exception")
    if x > 10:
        raise MyError("Here value of x is gt 10 so raising this exception")
    if x < 10:
        raise MyError("Here value of x is lt 10 so raising this exception")
except MyError as e:
    print("Reached MyError block and error message is:", e)

print("#"*40, end="\n\n")
############################


print("User Defined Exception Classes Example-2")
print("-"*20)
# ---------------


class MyError(Exception):
    def debug(self):
        print("This is debug")
    def help(self):
        print("This is help")

# So, above class is Empty class and valid exception class
# - valid exception class means, we can specify in the except-block
#   and 'except-block' will be able to understand/accept that error

x = 10
try:

    if x == 10:
        raise MyError("Here value of x is 10 so raising this exception")
    if x > 10:
        raise MyError("Here value of x is gt 10 so raising this exception")
    if x < 10:
        raise MyError("Here value of x is lt 10 so raising this exception")
except MyError as e:
    print("Reached MyError block and error message is:", e)
    print("Debug:", e.debug())
    print("Help:", e.help())

print("#"*40, end="\n\n")
############################
