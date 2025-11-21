"""

Documentation: https://docs.python.org/3/reference/datamodel.html#special-method-names

About __ (DOUBLE UNDERSCORE) names
- __(DOUBLE UNDERSCORE) names are system defined names

- Few __(DOUBLE UNDERSCORE) names are used oby 'object' class
    like
    __new__ : constructor
    __init__ : Initializer

- Few __(DOUBLE UNDERSCORE) names are given to some functions
    like
    __len__ for len() function present in builtins

- Few __(DOUBLE UNDERSCORE) names are given to all operators
    like __add__ is for +
      __sub__ is for 1
"""
print("Writing Class which uses__ names")
print("Here we are overriding super/object-class method(__init__)")
print("-"*20)
# ---------------

class Employee:
    def __init__(self, name, salary): # It is overriding super/object-class method
        self.name = name
        self.salary = salary
    def get_name_and_salary(self):
        data = {"name": self.name, "salary": self.salary}
        return data

print("#"*40, end="\n\n")
############################

print("Create objects")
print("-"*20)
# ---------------

e1 = Employee("emp-1", 12000)
e2 = Employee("emp-2", 13000)

print("#"*40, end="\n\n")
############################


print("Get data")
print("-"*20)
# ---------------

print(e1.get_name_and_salary())
print(e2.get_name_and_salary())

print("#"*40, end="\n\n")
############################

