"""
Program on tabular data processing using pandas library
"""

"""
Problem Statement:

Get data from below resources
1. log_report_1.txt
2. log_report_4.json
3. mydb.sqlite3
4. web_scraping_report.json

merge all and produce single consolidated report in below format

final_report.csv
final_report.xlsx
final_report.json
"""

print("Get data from log_report_1.txt")
print("-"*20)
# ---------------

import pandas as pd
log_report_1_df = pd.read_csv("log_report_1.txt", sep="\t")
print(log_report_1_df)

print("#"*40, end="\n\n")
############################

print("Get data from log_report_4.json")
print("-"*20)
# ---------------

import pandas as pd
log_report_4_df = pd.read_json("log_report_4.json")
print(log_report_4_df)

print("#"*40, end="\n\n")
############################


print("Rotate DataFrame")
print("-"*20)
# ---------------

log_report_4_df = log_report_4_df.transpose()
print(log_report_4_df)

print("#"*40, end="\n\n")
############################

print("List all columns")
print("-"*20)
# ---------------

print(log_report_4_df.columns)

print("#"*40, end="\n\n")
############################

print("After Renaming: List of all columns")
print("-"*20)
# ---------------

log_report_4_df.columns = ["IP", "DATE", "URL"]
print(log_report_4_df)

print("#"*40, end="\n\n")
############################

print("Get data from mydb.sqlite3")
print("-"*20)
# ---------------

import sqlite3
my_db_connection = sqlite3.connect("mydb.sqlite3")

import pandas as pd
my_db_df = pd.read_sql("SELECT * FROM mytable", my_db_connection)
print(my_db_df)

print("#"*40, end="\n\n")
############################

# print("Get data from web_scraping_report.json")
# print("-"*20)
# # ---------------
#
# # BELOW CODE will give error, because web_scraping_report.json
# # file is not tabular data compatible
#
# import pandas as pd
# web_scraping_report_df = pd.read_json("web_scraping_report.json")
# print(web_scraping_report_df)
#
# print("#"*40, end="\n\n")
# ############################

print("Get data from web_scraping_report.json")
print("-"*20)
# ---------------

my_json_file_handle = open(file="web_scraping_report.json", mode="r")

import json
json_file_content = json.load(my_json_file_handle)
my_json_file_handle.close()

print(json_file_content)

print("#"*40, end="\n\n")
############################


print("Keep title tag text also in list")
print("-"*20)
# ---------------

json_file_content["title_tag_text"] = [ json_file_content["title_tag_text"] ]
print(json_file_content)

print("#"*40, end="\n\n")
############################

print("Working on script tag")
print("-"*20)
# ---------------

all_keys_list = list( json_file_content["script_tag"].keys() )

all_values_list = list( json_file_content["script_tag"].values() )

json_file_content["script_tag_parameters"] = all_keys_list
json_file_content["script_tag_values"] = all_values_list

# Remove existing script_tag from the dictionary
json_file_content.pop("script_tag")

print(json_file_content)

print("#"*40, end="\n\n")
############################

print("Create DataFrame class object")
print("-"*20)
# ---------------

# my_web_scraping_report_df = pd.DataFrame(data=json_file_content.values(), columns=json_file_content.keys())
my_web_scraping_report_df = pd.DataFrame(data=json_file_content.values())
print(my_web_scraping_report_df)

print("#"*40, end="\n\n")
############################

print("Rotate DataFrame")
print("-"*20)
# ---------------

my_web_scraping_report_df = my_web_scraping_report_df.transpose()
print(my_web_scraping_report_df)

print("#"*40, end="\n\n")
############################

print("Provide column names to DataFrame")
print("-"*20)
# ---------------

my_web_scraping_report_df.columns = json_file_content.keys()
print(my_web_scraping_report_df)

print("#"*40, end="\n\n")
############################

print("""
# Merge these 3. One below the other
log_report_1_df
log_report_4_df
my_db_df
""")
print("-"*20)
# ---------------

all_in_one_df = pd.concat([log_report_1_df, log_report_4_df, my_db_df], axis=0)
# axis=0 : Vertical merging : One below the other
# axis=1 : Horizontal merging : One after the other
print(all_in_one_df)

print("#"*40, end="\n\n")
############################

print("Reset index")
print("-"*20)
# ---------------

all_in_one_df = all_in_one_df.reset_index(drop=True)
# drop=True : delete existing index column
print(all_in_one_df)

print("#"*40, end="\n\n")
############################

print("""
Merge 

all_in_one_df
my_web_scraping_report_df

Vertically
""")
print("-"*20)
# ---------------

all_in_one_df = pd.concat([all_in_one_df, my_web_scraping_report_df], axis=1)
print(all_in_one_df)

print("#"*40, end="\n\n")
############################


print("Empty Cells in one column")
print("-"*20)
# ---------------

print(all_in_one_df["IP"].isnull())

print("#"*40, end="\n\n")
############################


print("Empty Cells in Entire data")
print("-"*20)
# ---------------

print(all_in_one_df.isnull())

print("#"*40, end="\n\n")
############################

print("Total Empty Cells in Entire data")
print("-"*20)
# ---------------

print(all_in_one_df.isnull().sum())

print("#"*40, end="\n\n")
############################

print("Total Empty Cells in Entire data")
print("-"*20)
# ---------------

print(all_in_one_df.isnull().sum().sum())

print("#"*40, end="\n\n")
############################

print("Fill Empty Cells in Entire data with 'python training'")
print("-"*20)
# ---------------

all_in_one_df = all_in_one_df.fillna('python training')
print(all_in_one_df.isnull().sum().sum())

print("#"*40, end="\n\n")
############################

print("Write to files")
print("-"*20)
# ---------------

all_in_one_df.to_csv("final_report.csv", index=False)
all_in_one_df.to_excel("final_report.xlsx", index=False)

all_in_one_df.to_json("final_report_1.json")
rotated_df = all_in_one_df.transpose()
rotated_df.to_json("final_report_2.json")

all_in_one_df.to_xml("final_report.xml")
all_in_one_df.to_sql("web_scraping_data_table", con=my_db_connection, if_exists="replace")

print("""
Created below files and new table in database as well,
please check

Files are:

final_report.csv
final_report.xlsx
final_report.xml
final_report_1.json
final_report_2.json

database table name:
web_scraping_data_table
""")

print("#"*40, end="\n\n")
############################


