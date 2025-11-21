"""
Supporting + operator:

If we want to support for + then we need to add method __add_()
"""

print("Supporting + operator:")
print("-"*20)
# ---------------

class Employee:
    def __init__(self, name):
        self.name = name
    def __add__(self, second_object): # self=e1, second_object=e2
        concat_result = self.name + second_object.name
        return concat_result

print("#"*40, end="\n\n")
############################


print("Create 2 objects")
print("-"*20)
# ---------------

e1 = Employee("Emp-1")
e2 = Employee("Emp-2")

print("#"*40, end="\n\n")
############################


print("Adding 'e1' and 'e2'")
print("-"*20)
# ---------------

# Use to concate both employee names
result = e1 + e2
print(result)

print("#"*40, end="\n\n")
############################


