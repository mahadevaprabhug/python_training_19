"""
How to store data inside each object and how to access that data

In this section, 2 terminologies
1) Class Variables
2) Instance Variables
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

print("#"*40, end="\n\n")
############################

print("Store Data")
print("-"*20)
# ---------------

Employee.company_name = "XYZ Company"
Employee.company_address = "XYZ Address"
# inside 'Employee' object, we have 2 variables i.e, 1) company_name 2) company_address

e1.name = "emp-1"
e1.email = "emp-1@someemail.com"
# inside 'e1' object, we have 2 variables i.e, 1) name 2) email

e2.name = "emp-2"
e2.email = "emp-2@someemail.com"
e2.phone = "0123456789"
# inside 'e2' object, we have 3 variables i.e, 1) name 2) email 3) phone

print("#"*40, end="\n\n")
############################

print("Get Data")
print("-"*20)
# ---------------

print("Company Name:", Employee.company_name)
print("Company Address:", Employee.company_address, end="\n\n")

print("Employee 1 Name:", e1.name)
print("Employee 1 Email:", e1.email, end="\n\n")

print("Employee 2 Name:", e2.name)
print("Employee 2 Email:", e2.email)
print("Employee 2 Phone:", e2.phone, end="\n\n")

print("#"*40, end="\n\n")
############################
