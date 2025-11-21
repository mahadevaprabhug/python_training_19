"""
Why object?

In this section, we will learn 2 words/terminologies
1. Encapsulation: To keep data and methods together
2. Abstraction: We are writing methods inside the class, so that
    end user of the class can directly use those methods without
    knowing any implementation of those methods.
"""

print("List of methods presents inside the class 'str' :")
print("-"*20)
# ---------------

print(dir(str))

print("#"*40, end="\n\n")
############################

print("Create object_1 in the memory location")
print("-"*20)
# ---------------

object_1 = "Hello"

print("#"*40, end="\n\n")
############################

print("print DATA present inside object_1")
print("-"*20)
# ---------------

print(object_1)

print("#"*40, end="\n\n")
############################

print("print METHODS present inside object_1")
print("-"*20)
# ---------------

print(dir(object_1))

print("#"*40, end="\n\n")
############################

print("Create object_2 in the memory location")
print("-"*20)
# ---------------

object_2 = "Hi"

print("#"*40, end="\n\n")
############################

print("print DATA present inside object_2")
print("-"*20)
# ---------------

print(object_2)

print("#"*40, end="\n\n")
############################

print("print METHODS present inside object_2")
print("-"*20)
# ---------------

print(dir(object_2))

print("#"*40, end="\n\n")
############################
