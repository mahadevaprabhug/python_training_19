"""
Pandas library
- Pandas library is for tabular data like xlsx, csv, db, json, html etc
- Pandas library is having many classes and many functions
- Main class in Pandas library is, 'DataFrame' class

Documentation: https://pypi.org/project/pandas/
"""

"""
About 'DataFrame' class
- 'DataFrame' class is written for tabular data like xlsx, csv, db, json, html etc
- Inside, 'DataFrame' class, methods related to tabular data processing 
"""
print("Inside 'pandas' library")
print("-"*20)
# ---------------

import pandas as pd
print(dir(pd))

print("#"*40, end="\n\n")
############################

print("Inside 'DataFrame' class")
print("-"*20)
# ---------------

import pandas as pd
print(dir(pd.DataFrame))

print("#"*40, end="\n\n")
############################

print("DataFrame Example - 1")
print("Store Values")
print("-"*20)
# ---------------

import pandas as pd
my_df = pd.DataFrame([[10, 20, 30, 40, 50],[60, 70, 80, 90, 100], [110, 120, 130, 140, 150]])
print(my_df)

print("#"*40, end="\n\n")
############################

print("DataFrame Example - 2")
print("Store Values")
print("-"*20)
# ---------------

import pandas as pd
my_df = pd.DataFrame([[10, 20, 30, 40, 50],[60, 70, 80, 90, 100], [110, 120, 130, 140, 150]],
                     columns=["c1", "c2", "c3", "c4", "c5"],
                     index=["r1", "r2", "r3"])
print(my_df)

print("#"*40, end="\n\n")
############################

print("DataFrame Example - 3")
print("Slicing: We can use index to slice dataframe")
print("-"*20)
# ---------------

import pandas as pd
my_df = pd.DataFrame([[10, 20, 30, 40, 50],[60, 70, 80, 90, 100], [110, 120, 130, 140, 150]],
                     columns=["c1", "c2", "c3", "c4", "c5"],
                     index=["r1", "r2", "r3"])

print("my_df:", my_df, sep="\n", end="\n\n")

# iloc[row_index, column index]
print("One Cell:", my_df.iloc[0,0], sep="\n", end="\n\n")

print("#"*40, end="\n\n")
############################

print("DataFrame Example - 4")
print("Slicing: Getting One Row")
print("-"*20)
# ---------------

import pandas as pd
my_df = pd.DataFrame([[10, 20, 30, 40, 50],[60, 70, 80, 90, 100], [110, 120, 130, 140, 150]],
                     columns=["c1", "c2", "c3", "c4", "c5"],
                     index=["r1", "r2", "r3"])

print("my_df:", my_df, sep="\n", end="\n\n")

# iloc[row_index, column index]
print("One Row:", my_df.iloc[0], sep="\n", end="\n\n")

print("#"*40, end="\n\n")
############################

print("DataFrame Example - 5")
print("Slicing: Getting One Column")
print("-"*20)
# ---------------

import pandas as pd
my_df = pd.DataFrame([[10, 20, 30, 40, 50],[60, 70, 80, 90, 100], [110, 120, 130, 140, 150]],
                     columns=["c1", "c2", "c3", "c4", "c5"],
                     index=["r1", "r2", "r3"])

print("my_df:", my_df, sep="\n", end="\n\n")

# iloc[row_index, column index]
print("One Row:", my_df.iloc[:,1], sep="\n", end="\n\n") # all rows, column-1

print("#"*40, end="\n\n")
############################

print("DataFrame Example - 6")
print("Slicing: Getting Few rows")
print("-"*20)
# ---------------

import pandas as pd
my_df = pd.DataFrame([[10, 20, 30, 40, 50],[60, 70, 80, 90, 100], [110, 120, 130, 140, 150]],
                     columns=["c1", "c2", "c3", "c4", "c5"],
                     index=["r1", "r2", "r3"])

print("my_df:", my_df, sep="\n", end="\n\n")

# iloc[row_index, column index]
print("Few Rows:", my_df.iloc[0:2], sep="\n", end="\n\n") # all rows, column-1

print("#"*40, end="\n\n")
############################

print("DataFrame Example - 7")
print("Trying sum() method")
print("-"*20)
# ---------------

import pandas as pd
my_df = pd.DataFrame([[10, 20, 30, 40, 50],[60, 70, 80, 90, 100], [110, 120, 130, 140, 150]],
                     columns=["c1", "c2", "c3", "c4", "c5"],
                     index=["r1", "r2", "r3"])

print("my_df:", my_df, sep="\n", end="\n\n")

print("Sum of my_df:", my_df.sum(), sep="\n", end="\n\n")

print("#"*40, end="\n\n")
############################

print("DataFrame Example - 8")
print("Trying sum() method")
print("-"*20)
# ---------------

import pandas as pd
my_df = pd.DataFrame([[10, 20, 30, 40, 50],[60, 70, 80, 90, 100], [110, 120, 130, 140, 150]],
                     columns=["c1", "c2", "c3", "c4", "c5"],
                     index=["r1", "r2", "r3"])

print("my_df:", my_df, sep="\n", end="\n\n")

print("Sum of my_df:", my_df.sum().sum(), sep="\n", end="\n\n")

print("#"*40, end="\n\n")
############################
