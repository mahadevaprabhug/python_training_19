"""
set:
        - We already have options to store multiple values like list of employee names
        - We can keep UNIQUE values
        - NO index number will be assigned all the values
        - unordered collection. Order of the values will be keep changing everytime when we run the program
"""

print(" set PART-1")
print("Store multiple values like list of employee names")
print("-"*20)
# ---------------

my_set = {"emp1", "emp2", "emp3", "emp1", "emp2", "emp3"}
print(my_set)
# OR
my_set = set(["emp1", "emp2", "emp3", "emp1", "emp2", "emp3"])
print(my_set)

print("#"*40, end="\n\n")
############################

# ---------------
# Indexing is not present, if we want indexing then we can convert to other types like list/tuple etc
##############
# L = list(my_set)
# F = set(L)
# T = tuple(L)
############################

print(" set PART-2")
print("METHODS present inside 'set' class")
print("-"*20)
# ---------------

print(dir(set))
# OR
print(dir(my_set))

print("#"*40, end="\n\n")
############################

print(" set PART-3")
print("union, intersection, difference methods")
print("-"*20)
# ---------------

sb_account_customers = set(["customer1", "customer2", "customer3", "customer4"])
print("sb_account_customers: ", sb_account_customers)
loan_account_customers = set(["customer3", "customer4", "customer5", "customer6"])
print("loan_account_customers: ", loan_account_customers, end="\n\n")

all_customers = sb_account_customers.union(loan_account_customers)
print("all_customers: ", all_customers, end="\n\n")

customers_having_both = all_customers.intersection(loan_account_customers)
print("customers_having_both: ", customers_having_both, end="\n\n")

customers_not_having_loan = sb_account_customers.difference(loan_account_customers)
print("customers_not_having_loan: ", customers_not_having_loan, end="\n\n")

print("#"*40, end="\n\n")
############################

print(" set PART-4")
print("Add/Remove/Update methods")
print("-"*20)
# ---------------

sb_account_customers = set(["customer1", "customer2", "customer3", "customer4"])
print("sb_account_customers: ", sb_account_customers)

# Add
sb_account_customers.add("customer5")
print("sb_account_customers after adding 'customer5': ", sb_account_customers, end="\n\n")

# Update
another_sb_account_customers = set(["customer10", "customer20", "customer30", "customer40"])
print("another_sb_account_customers: ", another_sb_account_customers)
sb_account_customers.update(another_sb_account_customers)
print("sb_account_customers after updating another_sb_account_customers: ", sb_account_customers, end="\n\n")

# Remove cust-2 and add cust-200
sb_account_customers.remove("customer2")
print("sb_account_customers after removing cust-2: ", sb_account_customers)
sb_account_customers.add("customer200")
print("sb_account_customers after adding cust-200: ", sb_account_customers)

print("#"*40, end="\n\n")
############################
