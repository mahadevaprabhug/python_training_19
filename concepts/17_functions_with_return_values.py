"""
2 Cases:
Case-1: How to access values outside the function
Case-2: How to pass values to variables present inside the function

In this program, we will discuss
Case-1: How to access values outside the function
"""


# ---------------
# Steps to return values from the function
#############
# Step-1: Inside function, use 'return' statement to specify values which we want to send outside
# Step-2: Assign function call to some variable so that returned value will be stored in that variable
############################

print("Function returning SINGLE value")
print("-"*20)
# ---------------

def employee():
    name = "emp-1"
    company = "comp-1"
    print("Name:", name)
    print("Company:", company)
    # Step-1: Inside function, use 'return' statement to specify values which we want to send outside
    return name

# Step-2: Assign function call to some variable so that returned value will be stored in that variable
received_value = employee()
print("Received value:", received_value)

print("#"*40, end="\n\n")
############################

print("Function returning MULTIPLE values: TUPLE")
print("-"*20)
# ---------------

def employee():
    name = "emp-1"
    company = "comp-1"
    print("Name:", name)
    print("Company:", company)
    # Step-1: Inside function, use 'return' statement to specify values which we want to send outside
    return (name, company)

# Step-2: Assign function call to some variable so that returned value will be stored in that variable
received_value = employee()
print("Received value:", received_value)

print("#"*40, end="\n\n")
############################

print("Function returning MULTIPLE values: LIST")
print("-"*20)
# ---------------

def employee():
    name = "emp-1"
    company = "comp-1"
    print("Name:", name)
    print("Company:", company)
    # Step-1: Inside function, use 'return' statement to specify values which we want to send outside
    return [name, company]

# Step-2: Assign function call to some variable so that returned value will be stored in that variable
received_value = employee()
print("Received value:", received_value)

print("#"*40, end="\n\n")
############################

print("Function returning MULTIPLE values: DICTIONARY")
print("-"*20)
# ---------------

def employee():
    name = "emp-1"
    company = "comp-1"
    print("Name:", name)
    print("Company:", company)
    # Step-1: Inside function, use 'return' statement to specify values which we want to send outside
    return {"name": name, "company": company}

# Step-2: Assign function call to some variable so that returned value will be stored in that variable
received_value = employee()
print("Received value:", received_value)

print("#"*40, end="\n\n")
############################
