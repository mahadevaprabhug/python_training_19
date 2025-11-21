"""
2 Things:

1. List of directories where 'import-statement' will check for
    the library which we mentioned in 'import-statement'

2. How to add new location
"""

print("""
1. List of directories where 'import-statement' will check for 
    the library which we mentioned in 'import-statement'
""")
print("-"*20)
# ---------------

import sys
print(sys.path) # 'import-statement' will refer this list of directories

print("#"*40, end="\n\n")
############################

print("2. How to add new location")
print("-"*20)
# ---------------

import sys
new_location_1 = r"D:\mylib1"
new_location_2 = r"D:\mylib2"

sys.path.append(new_location_1)
sys.path.append(new_location_2)
print(sys.path)

print("#"*40, end="\n\n")
############################
