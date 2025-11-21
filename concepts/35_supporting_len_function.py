"""
Supporting builtin len() function.
To support builtin len() function., we need to write method __len__ in our class
"""

print("Supporting builtin len() function.")
print("-"*20)
# ---------------

class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary
    def get_name_and_salary(self):
        data = {"name": self.name, "salary": self.salary}
        return data
    def __len__(self):
        length = len(self.name)
        return length

print("#"*40, end="\n\n")
############################

print("Creating an Employee object.")
print("-"*20)
# ---------------

e1 = Employee("emp-1", 20000)
e2 = Employee("emp-2", 20000)

print("#"*40, end="\n\n")
############################

print("Get Employee details")
print("-"*20)
# ---------------

print("e1 details:", e1.get_name_and_salary())
print("e2 details:", e2.get_name_and_salary())

print("#"*40, end="\n\n")
############################

print("Length of both employee name")
print("-"*20)
# ---------------

print("Length of employee 1 name:", len(e1))
print("Length of employee 2 name:", len(e2))

print("#"*40, end="\n\n")
############################
