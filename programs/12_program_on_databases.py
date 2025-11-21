"""
Program on databases:
    We have libraries for every database
"""

"""
Problem Statement:

Get data from sample_data.txt

then

extract
IP
DATE
URL
using regular expression

then

send extracted data to database
"""

"""
We need one database.
- We can use SQLite database
- SQLite database is small database,
- SQLite database is not running any db-server
- SQLite database is just single database file
"""

"""
How to create/communicate with SQLIte databases?

2 OPTIONs we have to create/communicate with SQLIte databases
OPTION-1: Install SQLite database software
OPTION-2: WITHOUT Installing SQLITE database software, using
        python library sqlite3, we can create/communicate with SQLIte databases
"""

print("Create database and table")
print("-"*20)
# ---------------

import sqlite3

print("Creating/Connecting to SQLite database")
my_db_connection = sqlite3.connect("mydb.sqlite3")
print("Done\n")

print("Creating cursor object")
my_db_cursor = my_db_connection.cursor()
print("Done\n")

print("Create table if not present")
my_sql_query="""
CREATE TABLE IF NOT EXISTS mytable (
IP VARCHAR(100),
DATE VARCHAR(100),
URL VARCHAR(100)
)
"""
my_db_cursor.execute(my_sql_query)
print("Done\n")

print("#"*40, end="\n\n")
############################

print("Get data from sample_data.txt")
print("-"*20)
# ---------------

my_log_file_handle = open(file=r"sample_data.txt", mode="r")
log_file_content = my_log_file_handle.readlines()
my_log_file_handle.close()

print(log_file_content)

print("#"*40, end="\n\n")
############################

print("Extract IP, DATE, URL and write to database")
print("-"*20)
# ---------------

import re
for each_line in log_file_content:
    match_result = re.match(r'(\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}).*(\d{2}/[a-zA-Z]{3}/\d{4}).*(http[s]?://[a-zA-Z./_0-9]+)', each_line)
    if match_result is not None:
        ip = match_result.group(1)
        dt = match_result.group(2)
        url = match_result.group(3)
        my_sql_query = f"INSERT INTO mytable VALUES ('{ip}', '{dt}', '{url}')"
        print("Execute query:", my_sql_query)
        my_db_cursor.execute(my_sql_query)
        print("One Record Inserted")

my_db_connection.commit()
print("All records are inserted, Please check database")

print("#"*40, end="\n\n")
############################

print("Get data from database")
print("-"*20)
# ---------------

my_sql_query = "SELECT * FROM mytable;"
print("Execute query:", my_sql_query)

my_db_cursor.execute(my_sql_query)

my_db_result = my_db_cursor.fetchall()
print(my_db_result)

my_db_cursor.close()

print("#"*40, end="\n\n")
############################

