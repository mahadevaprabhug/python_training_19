"""
Dictionary:
        - We already have options to store multiple values like list of employee names
        - We can keep DUPLICATE values
        - MANUALLY, we-need-to/we-have-to provide index to each value.
            Also called KEY/VALUE pair
"""
print("Dictionary PART-1")
print("Store Values")
print("-"*20)
# ---------------

my_dictionary_1 = {0: 10, 1: "Python", 2: "Online"}

# FOR KEYS: We can use int, float, string, tuple
# FOR VALUES: We can store any type of value in dictionary
my_dictionary_2 = {
    "duration": 10,
    "course": "Python",
    "mode": ["Online", "Offline"],
    "trainer": {"fname": "abc", "lname": "xyz"}
}

print("my_dictionary_1:", my_dictionary_1)
print("my_dictionary_2:", my_dictionary_2)

print("#"*40, end="\n\n")
############################

print("Dictionary PART-2")
print("Access each value using 'KEY'")
print("-"*20)
# ---------------

my_dictionary = {
    "duration": 10,
    "course": "Python",
    "mode": ["Online", "Offline"],
    "trainer": {"fname": "abc", "lname": "xyz"}
}
print("my_dictionary:", my_dictionary, end="\n\n")

print("Duration:", my_dictionary["duration"])
print("Course:", my_dictionary["course"])
print("Mode:", my_dictionary["mode"])
print("Trainer:", my_dictionary["trainer"])

print("#"*40, end="\n\n")
############################

print("Dictionary PART-3")
print("METHODS present in dict class")
print("-"*20)
# ---------------

print(dir(dict))
# OR
print(dir(my_dictionary))

print("#"*40, end="\n\n")
############################

print("Dictionary PART-4")
print("Add/Remove/Update values")
print("-"*20)
# ---------------

my_dictionary = {
    "duration": 10,
    "course": "Python",
}
print("my_dictionary:", my_dictionary, end="\n\n")

# ADD/Update: same procedure for both adding/updating. If key present then update else add new record
my_dictionary["mode"] = "Offline"
print("my_dictionary after adding new value 'mode=offline':", my_dictionary, end="\n\n")

# Delete
my_dictionary.pop("duration")
print("my_dictionary after deleting 'duration':", my_dictionary, end="\n\n")

print("#"*40, end="\n\n")
############################
