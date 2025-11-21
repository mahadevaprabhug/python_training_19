"""
lists:
        - We already have options to store multiple values like list of employee names
        - We can keep DUPLICATE values
        - Automatically index number will be assigned all the values
"""

print("list PART-1")
print("Store multiple values like list of employee names")
print("-"*20)
# ---------------

my_list = [10, 12.5, "Java", "Python", (100, 200)]
print(my_list)

print("#"*40, end="\n\n")
############################

print("list PART-2")
print("Indexes are similar to strings, so all 4 things will work here as well")
print("-"*20)
# ---------------

print("0th Value:", my_list[0])
print("1st Value:", my_list[1])
print("2nd Value:", my_list[2])
print("3rd Value:", my_list[3])
print("4th Value:", my_list[4])

print("#"*40, end="\n\n")
############################


print("list PART-3")
print("Methods present inside 'list' class")
print("-"*20)
# ---------------

print(dir(list))
# OR
print(dir(my_list))

print("#"*40, end="\n\n")
############################

print("list PART-4")
print("Learning 'count' method")
print("-"*20)
# ---------------

my_list = ["Java", "Python", "Java", "Java", "Java", "Java", "Java"]
print(my_list)

count_of_java = my_list.count("Java")
print("count_of_java =", count_of_java, end="\n\n")

print("#"*40, end="\n\n")
############################

print("list PART-5")
print("ADD/UPDATE/REMOVE methods")
print("-"*20)
# ---------------

my_list = ["Java", "Python", "Java", "Java", "Java", "Java", "Java"]
print("my_list:", my_list, end="\n\n")

# Add
my_list.append("C++")
print("my_list after adding new value 'C++':", my_list, end="\n\n")

# Update
my_list[3] = "Perl"
print("my_list after updating index-3 value to 'Perl':", my_list, end="\n\n")

# Remove
my_list.remove("Java") # From the beginning, 1st occurance of 'Java' will be removed
print("my_list after removing 'Java':", my_list, end="\n\n")

print("#"*40, end="\n\n")
############################
