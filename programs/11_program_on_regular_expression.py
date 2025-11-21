"""
Program on regular expression
"""

"""
Get data from sample_data.txt

then

extract
IP
DATE
URL
using regular expression
"""

print("Get data from sample_data.txt")
print("-"*20)
# ---------------

my_log_file_handle = open(file=r"sample_data.txt", mode="r")
log_file_content = my_log_file_handle.readlines()
my_log_file_handle.close()

print(log_file_content)

print("#"*40, end="\n\n")
############################

print("Check whether the line is starting with Any IP address: (Yes/No): Providing Actual IP")
print("-"*20)
# ---------------

import re
for each_line in log_file_content:
    match_result = re.match('123.123.123.123', each_line)
    print("Each Line:", each_line)
    print("Match Result:", match_result)
    print("-"*20, end="\n\n")

print("#"*40, end="\n\n")
############################

print("Check whether the line is starting with Any IP address: (Yes/No): Writing PATTERN Example-1")
print("-"*20)
# ---------------

import re
for each_line in log_file_content:
    match_result = re.match(r'\d\d\d\.\d\d\d\.\d\d\d\.\d\d\d', each_line)
    print("Each Line:", each_line)
    print("Match Result:", match_result)
    print("-"*20, end="\n\n")

# COMMENT-1
r"""
Regular Expression:

Identifiers
-----------------
\d -> use this to tell it is any ONE digit between 0 to 9
. -> use this to tell it is any ONE any character
\. -> use this to tell it is only DOT(.)
"""


print("#"*40, end="\n\n")
############################

print("Check whether the line is starting with Any IP address: (Yes/No): Writing PATTERN Example-2")
print("-"*20)
# ---------------

import re
for each_line in log_file_content:
    match_result = re.match(r'\d{3}\.\d{3}\.\d{3}\.\d{3}', each_line)
    print("Each Line:", each_line)
    print("Match Result:", match_result)
    print("-"*20, end="\n\n")

# COMMENT-1
r"""
Regular Expression:

Quantifiers: We can specify quantity
-----------
\d -> \d 1 time
\d{3} -> \d 3 times
\d{1,3} -> \d can be one time or two times or three times
-----------
"""

print("#"*40, end="\n\n")
############################

print("Check whether the line is starting with Any IP address: (Yes/No): Writing PATTERN Example-3")
print("-"*20)
# ---------------

import re
for each_line in log_file_content:
    match_result = re.match(r'\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}', each_line)
    print("Each Line:", each_line)
    print("Match Result:", match_result)
    print("-"*20, end="\n\n")

# COMMENT-1
r"""
Regular Expression:

Quantifiers: We can specify quantity
-----------
\d -> \d 1 time
\d{3} -> \d 3 times
\d{1,3} -> \d can be one time or two times or three times
-----------
"""

print("#"*40, end="\n\n")
############################

print("Extract IP")
print("-"*20)
# ---------------

import re
for each_line in log_file_content:
    match_result = re.match(r'((\d{1,3})\.(\d{1,3})\.(\d{1,3})\.(\d{1,3}))', each_line)
    if match_result is not None:

        entire_ip = match_result.group(1)
        first_piece = match_result.group(2)
        second_piece = match_result.group(3)
        third_piece = match_result.group(4)
        fourth_piece = match_result.group(5)

        print("Entire IP:", entire_ip, end="\n\n")

        print("First Piece:", first_piece)
        print("Second Piece:", second_piece)
        print("Third Piece:", third_piece)
        print("Fourth Piece:", fourth_piece)

        print("-"*20, end="\n\n")


# COMMENT-1
r"""
put () to pattern which we want to capture
- this is called group
- each group will be having index number starting from 1
- how to know group number?
    -- from left of the pattern start checking open-bracket( '(' ) and assign the group number

"""

print("#"*40, end="\n\n")
############################

print("Extract IP, DATE")
print("-"*20)
# ---------------

import re
for each_line in log_file_content:
    match_result = re.match(r'(\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}).*(\d{2}/[a-zA-Z]{3}/\d{4})', each_line)
    if match_result is not None:
        ip = match_result.group(1)
        dt = match_result.group(2)
        print(ip, dt)

# COMMENT-1
r"""
Modifiers
-----------------
* -> use this to tell 0 or more times
+ -> use this to tell 1 or more times
? -> use this to tell 0 or 1 times 
-----------------
"""

# COMMENT-2
r"""
26/Apr/2000

pattern for '26'
---------
\d\d # exactly 2 digits
\d{2} # exactly 2 digits
[0-9][0-9] # exactly 2 digits
[0-9]{2} # exactly 2 digits
[0-9]\d # exactly 2 digits
\d[0-9] # exactly 2 digits

\d{1,2} # minimum 1 digit, maximum 2 digits
\d?\d # minimum 1 digit, maximum 2 digits
[0-9]{1.2} # minimum 1 digit, maximum 2 digits
[0-9]?[0-9] # minimum 1 digit, maximum 2 digits
\d?[0-9] # minimum 1 digit, maximum 2 digits
[0-9]?\d # minimum 1 digit, maximum 2 digits
---------

pattern for 'Apr'
---------
[A-Z][a-z][a-z]
# OR
[A-Z][a-z]{2}
# OR
[A-Za-z]{3}
# OR
(Jan|Feb|Mar|Apr)
---------

"""

# COMMENT-3
r"""
Identifiers
----------
\d -> to tell any one digit
\D -> to tell any one non-digit, except digits, any characters
\w -> word character i.e any character in this group [a-zA-Z0-9_]
\W -> non-word character i.e any character except characters present in this group [^a-zA-Z0-9_]
 \s -> one space
 \S -> any character except space
----------
"""

# COMMENT-4
"""
Custom Identifiers
    use [] to make custom identifiers

Example-1:
[0-5] -> to tell one digitonly numbers between 0 to 5

Example-2:
[a-z] -> to tell any one lower case letter

Example-3:
[a9X!] -> any one character in this group of characters.
    it can be 'a' or it can be '9' or it can be 'X' or it can be '!'

"""


print("#"*40, end="\n\n")
############################

print("Extract IP, DATE, URL")
print("-"*20)
# ---------------

import re
for each_line in log_file_content:
    match_result = re.match(r'(\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}).*(\d{2}/[a-zA-Z]{3}/\d{4}).*(http[s]?://[a-zA-Z./_0-9]+)', each_line)
    if match_result is not None:
        ip = match_result.group(1)
        dt = match_result.group(2)
        url = match_result.group(3)
        print(ip, dt, url)

# COMMENT-1
r"""

http://search.netscape.com/Computers/Data_Formats/Document/Text/RTF

Making custom identifiers for URL
http[s]?://[a-zA-Z./_0-9]+

[a-zA-Z./_0-9]+
which means, [a-zA-Z./_0-9] character in group, one or more times

"""

# COMMENT-2
r"""
http[s]? -> s is optional or s is 0 or 1 occurrance
https? -> Now also, s is optional
[htttttttttttttps]? -> 0 or 1 occurrance of any ONE character in this group.
    which means, character can be 'h' or 't' or 'p' or 's' or 0-occurance
(https)? -> Now exact word 'https' is optional
"""

# COMMENT-3
r"""
Example-1

https://abc

Pattern:
https://[a-zA-Z./_0-9][a-zA-Z./_0-9][a-zA-Z./_0-9]
# OR
https://[a-zA-Z./_0-9]{3}

Example-2:
https://www.abc.com

Pattern:
https://[a-zA-Z./_0-9][a-zA-Z./_0-9][a-zA-Z./_0-9][a-zA-Z./_0-9][a-zA-Z./_0-9][a-zA-Z./_0-9][a-zA-Z./_0-9][a-zA-Z./_0-9][a-zA-Z./_0-9][a-zA-Z./_0-9][a-zA-Z./_0-9]
# OR
https://[a-zA-Z./_0-9]{11}
"""

print("#"*40, end="\n\n")
############################
