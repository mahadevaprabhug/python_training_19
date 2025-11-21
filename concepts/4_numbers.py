"""
Numbers:
        - We already have option to store numbers like 10, 12.5
"""

print("How to store numbers like 10, 12.5")
print("-"*20)
# ---------------

a = 10
# internally
# - 1st it will create object of builtin class 'int' in the memory location
# - Then it will store value 10 inside that object

b = 12.5
# internally
# - 1st it will create object of builtin class 'float' in the memory location
# - Then it will store value 12.5 inside that object

c = a + b
# internally
# - 1st it will create object of builtin class 'float' in the memory location
# - Then it will store value 12.5 inside that object

print("Value of a:", a)
print("Value of b:", b)
print("Value of c:", c)

print("#"*40, end="\n\n")
############################
