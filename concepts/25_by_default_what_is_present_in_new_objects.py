"""
By default, what is present in each new object which we created
"""

print("Writing our own class")
print("-"*20)
# ---------------

class Employee:
    pass

print("#"*40, end="\n\n")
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

print("By default, what DATA is present in each new object which we created")
print("-"*20)
# ---------------

print("DATA present in class-object 'Employee':", Employee)
print("DATA present in instance-object 'e1':", e1)
print("DATA present in instance-object 'e2':", e2)

print("#"*40, end="\n\n")
############################

print("By default, what METHODS are present in each new object which we created")
print("-"*20)
# ---------------

print("METHODS present in class-object 'Employee':", dir(Employee), sep="\n", end="\n\n")
print("METHODS present in instance-object 'e1':", dir(e1), sep="\n", end="\n\n")
print("METHODS present in instance-object 'e2':", dir(e2), sep="\n", end="\n\n")

print("#"*40, end="\n\n")
############################
