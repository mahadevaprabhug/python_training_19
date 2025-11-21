"""
About 'object' class
- 'object' class is builtin class
- 'object' class is very 1st class in python
- Inside 'object' class, we have basic methods which is required for each and every class to work
    Example:
        1) create objects.
            __new__() method
            __new__() method wil construct the object in memory location
            __new__() method is called CONSTRUCTOR
        2) Initialize the objects
            __init__() method

    Any many other basic methods are present inside 'object' class

- By default, when we write any class, one copy of the methods present inside 'object' class
    will be copied to each and every class.
- This behavior of copying from one class to another class is called INHERITANCE
"""

print("METHODS present in 'object' class")
print("-"*20)
# ---------------

print(dir(object))

print("#"*40, end="\n\n")
############################
