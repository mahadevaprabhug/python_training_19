"""
How to add methods:

our aim is to make one-class which has all 8 methods.

In this program, we are taking care of 2 things.

1st thing.
    We are implementing 2 new methods

    7) method to get company details from class-object and employee details from instance-object
    then write both company details and employee details to json file
        -- Inside this method, we need access to both 'CLASS-OBJECT' and 'INSTANCE-OBJECT'

    8) method to get both company details and employee details from json file
        -- Inside this method, we DON'T need access to any object

2nd thing:
    to take already implemented methods from previous class, we are using INHERITANCE
    so, we are extending existing class(parent-class/superclass) and adding new methods in new class(child-class/subclass)
"""

print("Employee class Version-1")
print("-"*20)
# ---------------

class EmployeeClassVersion1:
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

print("Employee class Version-2 extending Employee class Version-1")
print("-"*20)
# ---------------

class EmployeeClassVersion2(EmployeeClassVersion1):
    #     3) method to store employee details inside 'instance-object'
    #         -- Inside this method, we need access to 'INSTANCE-OBJECT'
    def store_employee_details(self, ename, eemail, ephone=None):
        self.employee_name = ename
        self.employee_email = eemail
        self.employee_phone = ephone

    #     4) method to get employee details from 'instance-object'
    #         -- Inside this method, we need access to 'INSTANCE-OBJECT'
    def get_employee_details(self):
        employee_details = {"employee_name": self.employee_name, "employee_email": self.employee_email, "employee_phone": self.employee_phone}
        return employee_details

print("#"*40, end="\n\n")
############################

print("Employee class Version-3 extending Employee class Version-2")
print("-"*20)
# ---------------

class EmployeeClassVersion3(EmployeeClassVersion2):
    #     5) method to get company details from 'class-object' and write company details to json file
    #         -- Inside this method, we need access to 'CLASS-OBJECT'
    @classmethod
    def write_company_details_to_json(cls, json_file_path):
        # Get company details
        company_details = cls.get_company_details()
        # OR
        company_details = {"company_name": cls.company_name, "company_address": cls.company_address}

        # write to json file
        my_json_file_handle = open(file=json_file_path, mode="w")

        import json
        json.dump(company_details, my_json_file_handle)

        my_json_file_handle.close()


    #     6) method to get company details from json file
    #         -- Inside this method, we DON'T need access to any object
    #             --- both class-object access and instance-object access are not required
    @staticmethod # This decorator will take care of NOT passing class or instance object in 1st argument
    def get_company_details_from_json(json_file_path):
        my_json_file_handle = open(file=json_file_path, mode="r")
        import json
        company_details = json.load(my_json_file_handle)
        my_json_file_handle.close()
        return company_details


print("#"*40, end="\n\n")
############################

print("Final Employee class extending Employee class Version-3")
print("-"*20)
# ---------------

class FinalEmployeeClass(EmployeeClassVersion3):
    #     7) method to get company details from class-object and employee details from instance-object
    #     then write both company details and employee details to json file
    #         -- Inside this method, we need access to both 'CLASS-OBJECT' and 'INSTANCE-OBJECT'

    # We decided to use OPTION-1 which uses instance method
    def write_company_employee_details_to_json(self, my_class_object, json_file_path):
        # Get data from both instance and class objects
        employee_details = self.get_employee_details()
        company_details = my_class_object.get_company_details()
        data = {"Employee Details": employee_details, "Company Details": company_details}

        # write to json file
        my_json_file_handle = open(file=json_file_path, mode="w")
        import json
        json.dump(data, my_json_file_handle)
        my_json_file_handle.close()

    #     8) method to get both company details and employee details from json file
    #         -- Inside this method, we DON'T need access to any object
    @staticmethod
    def get_company_employee_details_from_json(json_file_path):
        my_json_file_handle = open(file=json_file_path, mode="r")
        import json
        details = json.load(my_json_file_handle)
        my_json_file_handle.close()
        return details

print("#"*40, end="\n\n")
############################

# ---------------
# How to pass both 'CLASS-OBJECT' and 'INSTANCE-OBJECT' to method
#############
# OPTION-1: Using Instance method
#
#   - write instance method
#   - here, instance-object will be automatically passed to 'self',
#   so, in method definition, we can add one more argument to
#   receive class-object. So, while calling the method, manually pass
#   'class-object' to that argument
#
# OPTION-2: Using class method
#
#   - write class method
#   - here, class-object will be automatically passed to 'cls',
#   so, in method definition, we can add one more argument to
#   receive instance-object. So, while calling the method, manually pass
#   'instance-object' to that argument
#
# OPTION-3: Using static method
#
#   - write static method
#   - here, NO-object will be passed
#   so, in method definition, we can add 2  arguments. one argument is to
#   receive instance-object and second argument is to receive class-object.
#   So, while calling the method, manually pass
#   'instance-object' and 'class-object' both
#
############################

print("Create 2 objects for storing 2 employee details")
print("-"*20)
# ---------------

e1 = FinalEmployeeClass()
e2 = FinalEmployeeClass()

print("#"*40, end="\n\n")
############################

print("Store data")
print("-"*20)
# ---------------

FinalEmployeeClass.store_company_details("XYZ Company", "XYZ Address")
# Internally, for 1st argument in the method definition i.e, 'cls', 'class-object' 'FinalEmployeeClass'
#   will be passed automatically

e1.store_employee_details("emp-1", "emp-1@someemail.com")
# Internally, for 1st argument in the method definition i.e, 'self', 'instance-object' 'e1'
#   will be passed automatically

e2.store_employee_details("emp-2", "emp-2@someemail.com", "123456")
# Internally, for 1st argument in the method definition i.e, 'self', 'instance-object' 'e2'
#   will be passed automatically

FinalEmployeeClass.write_company_details_to_json("company_details.json")
# Internally no-object(class/instance) will be passed to write_company_details_to_json() method
print("Created company_details.json file. Please check")

json_file_name_1 = e1.employee_name + ".json"
e1.write_company_employee_details_to_json(FinalEmployeeClass, json_file_name_1)
# Internally, instance-object "e1" will be passed to "self" automatically,
# class-object 'FinalEmployeeClass' will be passed to 'my_class_object' argument
# in the method definition

json_file_name_2 = e2.employee_name + ".json"
e2.write_company_employee_details_to_json(FinalEmployeeClass, json_file_name_2)
# Internally, instance-object "e1" will be passed to "self" automatically,
# class-object 'FinalEmployeeClass' will be passed to 'my_class_object' argument
# in the method definition

print("#"*40, end="\n\n")
############################

print("Get data")
print("-"*20)
# ---------------

company_details = FinalEmployeeClass.get_company_details()
# Internally, for 1st argument in the method definition i.e, 'cls', 'class-object' 'FinalEmployeeClass'
#   will be passed automatically
print("company_details", company_details, end="\n\n")

employee_1_details = e1.get_employee_details()
# Internally, for 1st argument in the method definition i.e, 'self', 'instance-object' 'e1'
#   will be passed automatically
print("employee_1_details", employee_1_details, end="\n\n")

employee_2_details = e2.get_employee_details()
# Internally, for 1st argument in the method definition i.e, 'self', 'instance-object' 'e2'
#   will be passed automatically
print("employee_2_details", employee_2_details, end="\n\n")

json_file_content = FinalEmployeeClass.get_company_details_from_json("company_details.json")
# Internally no-object(class/instance) will be passed to get_company_details_from_json() method
print("json_file_content", json_file_content, end="\n\n")

employee_1_details = e1.get_company_employee_details_from_json(json_file_name_1)
print("Employee 1 details from json:", employee_1_details, end="\n\n")

employee_2_details = e2.get_company_employee_details_from_json(json_file_name_2)
print("Employee 2 details from json:", employee_2_details, end="\n\n")

print("#"*40, end="\n\n")
############################


print("Below json files are created by this program")
print("-"*20)
# ---------------

print(f"""
1. company_details.json
2. {json_file_name_1}
3. {json_file_name_2}
""")

print("#"*40, end="\n\n")
############################

