"""
Conditional Statement 'If': We can execute block of code based on the condition.
"""

print("Using only 'if-blocks'")
print("-"*20)
# ---------------

x = 10
if x == 10:
    print("x is equal to 10 line-1")
    print("x is equal to 10 line-2")
    print("x is equal to 10 line-3")

if x > 10:
    print("x is greater than 10 line-1")
    print("x is greater than 10 line-2")
    print("x is greater than 10 line-3")

if x < 10:
    print("x is less than 10 line-1")
    print("x is less than 10 line-2")
    print("x is less than 10 line-3")

print("#"*40, end="\n\n")
############################

print("Using only 'if-elif-blocks'")
print("-"*20)
# ---------------

x = 10
if x == 10:
    print("x is equal to 10 line-1")
    print("x is equal to 10 line-2")
    print("x is equal to 10 line-3")

elif x > 10:
    print("x is greater than 10 line-1")
    print("x is greater than 10 line-2")
    print("x is greater than 10 line-3")

elif x < 10:
    print("x is less than 10 line-1")
    print("x is less than 10 line-2")
    print("x is less than 10 line-3")

print("#"*40, end="\n\n")
############################

print("Using only 'if-elif-else-blocks'")
print("-"*20)
# ---------------

x = 10
if x == 10:
    print("x is equal to 10 line-1")
    print("x is equal to 10 line-2")
    print("x is equal to 10 line-3")

elif x > 10:
    print("x is greater than 10 line-1")
    print("x is greater than 10 line-2")
    print("x is greater than 10 line-3")

else:
    print("x is less than 10 line-1")
    print("x is less than 10 line-2")
    print("x is less than 10 line-3")

print("#"*40, end="\n\n")
############################

print("'if' with strings")
print("-"*20)
# ---------------

my_string = "Python"
print("my_string", my_string, end="\n\n")

if my_string == "Python":
    print("my_string is equal to 'Python'")

if "th" in my_string:
    print("substring 'th' found in my_string")

print("#"*40, end="\n\n")
############################

print("'if' with list/tuple/any other collections")
print("-"*20)
# ---------------

my_list = ["Java", "python", "perl"]
print("my_list", my_list, end="\n\n")

if my_list == ["Java", "python", "perl"]:
    print("my_list is equal to ['Java', 'python', 'perl']")

if "python" in my_list:
    print("Value 'python' present in my_list'")

print("#"*40, end="\n\n")
############################


print("'if' with dictionary:")
print("-"*20)
# ---------------

my_dictionary = {"duration": 10, "course": "python", "mode": "online"}
print("my_dictionary", my_dictionary, end="\n\n")

# >>> my_dictionary.keys()
# dict_keys(['duration', 'course', 'mode'])
if "duration" in my_dictionary.keys():
    print("Key 'duration' present in my_dictionary")

# >>> my_dictionary.values()
# dict_values([10, 'python', 'online'])
if "python" in my_dictionary.values():
    print("Value 'python' present in my_dictionary")

# >>> my_dictionary.items()
# dict_items([('duration', 10), ('course', 'python'), ('mode', 'online')])
# >>>
if ('course', 'python') in my_dictionary.items():
    print("Both key value present in my_dictionary")

print("#"*40, end="\n\n")
############################
