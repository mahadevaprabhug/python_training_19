"""
Program on plotting graphs

1. Seaborn:
    https://pypi.org/project/seaborn/

2. matplotlib:
    https://pypi.org/project/matplotlib/
"""

print("Get my_expenses data")
print("-"*20)
# ---------------

import pandas as pd
my_expenses_data_df = pd.read_excel("my_expenses.xlsx")
print(my_expenses_data_df)

print("#"*40, end="\n\n")
############################

print("Graph-1: plotting lineplot")
print("-"*20)
# ---------------

import matplotlib.pyplot as plt

import seaborn as sns
sns.lineplot(data=my_expenses_data_df)

plt.show()

print("#"*40, end="\n\n")
############################

print("Graph-2: plotting lineplot")
print("-"*20)
# ---------------

import matplotlib.pyplot as plt

import seaborn as sns
sns.lineplot(data=my_expenses_data_df, x="Month", y="Amount Spent")

plt.show()

print("#"*40, end="\n\n")
############################

print("Graph-3: plotting barplot")
print("-"*20)
# ---------------

import matplotlib.pyplot as plt

import seaborn as sns
sns.barplot(data=my_expenses_data_df, x="Month", y="Amount Spent")

plt.show()

print("#"*40, end="\n\n")
############################

print("Graph-4: plotting barplot using matplotlib")
print("-"*20)
# ---------------

import matplotlib.pyplot as plt

plt.bar(my_expenses_data_df["Month"], my_expenses_data_df["Amount Spent"])

plt.show()

print("#"*40, end="\n\n")
############################
