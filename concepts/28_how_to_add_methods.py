"""
How to add methods
"""

"""
Requirement:
1) method to store company details inside 'class-object'
2) method to get company details from 'class-object'
3) method to store employee details inside 'instance-object'
4) method to get employee details from 'instance-object'
5) method to get company details from 'class-object' and write company details to json file
6) method to get company details from json file
7) method to get company details from class-object and employee details from instance-object
    then write both company details and employee details to json file
8) method to get both company details and employee details from json file
"""

"""
Decide which object (class-object or instance-object) access we need inside each method

1) method to store company details inside 'class-object'
    -- Inside this method, we need access to 'CLASS-OBJECT'

2) method to get company details from 'class-object'
    -- Inside this method, we need access to 'CLASS-OBJECT'

3) method to store employee details inside 'instance-object'
    -- Inside this method, we need access to 'INSTANCE-OBJECT'

4) method to get employee details from 'instance-object'
    -- Inside this method, we need access to 'INSTANCE-OBJECT'

5) method to get company details from 'class-object' and write company details to json file
    -- Inside this method, we need access to 'CLASS-OBJECT'

6) method to get company details from json file
    -- Inside this method, we DON'T need access to any object
        --- class-object access and instance-object access are not required

7) method to get company details from class-object and employee details from instance-object
    then write both company details and employee details to json file
    -- Inside this method, we need access to both 'CLASS-OBJECT' and 'INSTANCE-OBJECT'
        
8) method to get both company details and employee details from json file
    -- Inside this method, we DON'T need access to any object
"""


"""
In this program, we will implement the following methods:

1) method to store company details inside 'class-object'
    -- Inside this method, we need access to 'CLASS-OBJECT'

2) method to get company details from 'class-object'
    -- Inside this method, we need access to 'CLASS-OBJECT'
"""

print("Writing class")
print("-"*20)
# ---------------

class Employee:
    # 1) method to store company details inside 'class-object'
    #     -- Inside this method, we need access to 'CLASS-OBJECT'
    @classmethod
    def store_company_details(cls, cn, ca):
        cls.company_name = cn
        cls.company_address = ca

    # 2) method to get company details from 'class-object'
    #     -- Inside this method, we need access to 'CLASS-OBJECT'
    @classmethod
    def get_company_details(cls):
        company_details = {"company_name": cls.company_name, "company_address": cls.company_address}
        return company_details

print("#"*40, end="\n\n")
############################

print("Store Company Details")
print("-"*20)
# ---------------

# Here, we are using 'class-object' so, no need to create any 'instance-objects'
Employee.store_company_details("XYZ Company", "XYZ Address")
# Internally, for 1st argument in the method definition i.e, 'cls', 'class-object' 'Employee'
#   will be passed automatically

print("#"*40, end="\n\n")
############################

print("Get Company Details")
print("-"*20)
# ---------------

company_details = Employee.get_company_details()
# Internally, for 1st argument in the method definition i.e, 'cls', 'class-object' 'Employee'
#   will be passed automatically

print(company_details)

print("#"*40, end="\n\n")
############################

# ---------------
# about '@classmethod'
#############
# - @classmethod is called 'decorator'
# - @classmethod is just a function
# - Speciality is, This function can be attached to any other functions.
# - Since we can call any method using either 'class-object' or 'instance-object',
#   @classmethod will take care of passing only 'class-object' to 'cls' even though
#   if we call that method using any other 'instance-objects'
############################