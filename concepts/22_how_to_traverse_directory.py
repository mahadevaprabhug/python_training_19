"""
os library:
Documentation: https://docs.python.org/3/library/os.html
"""
print(r"List of directories, subdirectories, files and folders in 'C:\python_training' folder:")
print("-"*20)
# ---------------

path = r"C:\python_training"

import os
list_of_dir_files = os.walk(path)
list_of_dir_files = list(list_of_dir_files)
print(list_of_dir_files)

print("#"*40, end="\n\n")
############################
