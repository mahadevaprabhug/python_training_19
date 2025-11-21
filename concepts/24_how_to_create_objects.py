"""
How to create objects:
    - Answer: using class, we can create n number objects in memory location

In this section, we will learn,
1. Class Object (only one object per class)
2. Instance Objects (we can create n number of objects)
"""
print("Writing our own class")
print("-"*20)
# ---------------

class Employee:
    pass

print("#"*40, end="\n\n")
############################

# ---------------
# About 'pass' keyword
#############
# - 'pass' is dummy keyword
# - use 'pass' keyword to keep any block empty like if-block, for-block,
#       while-block, function-block, class-block
############################

# ---------------
# About 'Employee' class
#############
# - 'Employee' class is empty class
# - 'Employee' class is empty class but valid class
# - 'valid class' means,
#       -- we can create objects
#       -- we can store data inside each object
#       -- since we don't have any methods defined inside 'Employee' class
#           NO methods present in each object
#
# Finally,
#       Using empty class 'Employee',
#           -- we can create objects
#           -- we can store data inside each object
#           -- we can access data from each object
############################

print("Create objects")
print("-"*20)
# ---------------

e1 = Employee()
e2 = Employee()

# Created 2 objects in memory location. 1) e1 2) e2

print("#"*40, end="\n\n")
############################

# ---------------
# Total we have 3 objects here
#############
# Class Object: Automatically, one object will get created in memory location in the name of class
#           so, that object name is class-name i.e, 'Employee'. This object is one per class. This
#           object is also called CLASS OBJECT. This object is created to store data which is
#           common for all instance objects.
#
# Instance Objects: which we created. e1 & e2.
############################