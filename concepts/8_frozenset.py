"""
Frozenset:
        - We already have options to store multiple values like list of employee names
        - We can keep UNIQUE values
        - NO index number will be assigned all the values
        - unordered collection. Order of the values will be keep changing everytime when we run the program
"""

print("Frozen set PART-1")
print("Store multiple values like list of employee names")
print("-"*20)
# ---------------

# We don't have shortcut for frozenset, so we need to use class name to create objects
my_fs = frozenset(["emp1", "emp2", "emp3", "emp1", "emp2", "emp3"])
print(my_fs)

print("#"*40, end="\n\n")
############################

# ---------------
# Indexing is not present, if we want indexing then we can convert to other types like list/tuple etc
##############
# L = list(my_fs)
# F = frozenset(L)
# T = tuple(L)
############################

print("Frozen set PART-2")
print("METHODS present inside 'frozenset' class")
print("-"*20)
# ---------------

print(dir(frozenset))
# OR
print(dir(my_fs))

print("#"*40, end="\n\n")
############################

print("Frozen set PART-3")
print("union, intersection, difference methods")
print("-"*20)
# ---------------

sb_account_customers = frozenset(["customer1", "customer2", "customer3", "customer4"])
print("sb_account_customers: ", sb_account_customers)
loan_account_customers = frozenset(["customer3", "customer4", "customer5", "customer6"])
print("loan_account_customers: ", loan_account_customers, end="\n\n")

all_customers = sb_account_customers.union(loan_account_customers)
print("all_customers: ", all_customers, end="\n\n")

customers_having_both = all_customers.intersection(loan_account_customers)
print("customers_having_both: ", customers_having_both, end="\n\n")

customers_not_having_loan = sb_account_customers.difference(loan_account_customers)
print("customers_not_having_loan: ", customers_not_having_loan, end="\n\n")

print("#"*40, end="\n\n")
############################
