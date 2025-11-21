"""
Tuples:
        - We already have options to store multiple values like list of employee names
        - We can keep DUPLICATE values
        - Automatically index number will be assigned all the values
"""

print("Tuple PART-1")
print("Store multiple values like list of employee names")
print("-"*20)
# ---------------

my_tuple = (10, 12.5, "Java", "Python", (100, 200))
print(my_tuple)

print("#"*40, end="\n\n")
############################

print("Tuple PART-2")
print("Indexes are similar to strings, so all 4 things will work here as well")
print("-"*20)
# ---------------

print("0th Value:", my_tuple[0])
print("1st Value:", my_tuple[1])
print("2nd Value:", my_tuple[2])
print("3rd Value:", my_tuple[3])
print("4th Value:", my_tuple[4])

print("#"*40, end="\n\n")
############################


print("Tuple PART-3")
print("Methods present inside 'Tuple' class")
print("-"*20)
# ---------------

print(dir(tuple))
# OR
print(dir(my_tuple))

print("#"*40, end="\n\n")
############################

print("Tuple PART-4")
print("Learning 'count' method")
print("-"*20)
# ---------------

my_tuple = ("Java", "Python", "Java", "Java", "Java", "Java", "Java")
print(my_tuple)

count_of_java = my_tuple.count("Java")
print("count_of_java =", count_of_java, end="\n\n")

print("#"*40, end="\n\n")
############################
