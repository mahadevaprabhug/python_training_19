"""
Get data from log_report_1.txt

then

extract
IP
DATE
URL

then

create a dictionary

then

write to log_report_4.json

Expected dictionary:
-------------------
my_dictionary = {
    0: ('123.123.123.123' , '26/Apr/2000' , 'http://www.jafsoft.com/asctortf/'),
    1: ('123.123.123.123' , '26/Apr/2000' , 'http://search.netscape.com/Computers/Data_Formats/Document/Text/RTF'),
    2: ('123.123.123.123' , '26/Apr/2000' , 'http://www.jafsoft.com/asctortf/'),
    3: ('123.123.123.123' , '26/Apr/2000' , 'http://www.jafsoft.com/asctortf/'),
    4: ('123.123.123.123' , '26/Apr/2000' , 'http://www.jafsoft.com/asctortf/'),
    5: ('123.123.123.123' , '26/Apr/2000' , 'http://www.jafsoft.com/asctortf/')
}
-------------------
"""

print("Get data from log_report_1.txt")
print("-"*20)
# ---------------

my_log_file_handle = open(file="sample_data.txt", mode='r')
log_file_content = my_log_file_handle.readlines()
my_log_file_handle.close()

print(log_file_content)

print("#"*40, end="\n\n")
############################

print("Extract and keep it in dictionary")
print("-"*20)
# ---------------

my_dictionary = {}
key = 0
for each_line in log_file_content:
    if each_line.startswith("123"):
        sp = each_line.split(" ")
        # print("splitted values:", sp)
        ip = sp[0]

        raw_date = sp[3]  # '[26/Apr/2000:00:23:51'
        start_index = 1
        end_index = raw_date.find(":")
        dt = raw_date[start_index:end_index]

        raw_url = sp[10]  # '"http://www.jafsoft.com/asctortf/"'
        start_index = 1
        end_index = -1
        url = raw_url[start_index:end_index]

        each_line_tuple = (ip, dt, url)
        my_dictionary[key] = each_line_tuple
        key = key + 1


print(my_dictionary)

print("#"*40, end="\n\n")
############################

print("write to log_report_4.json")
print("-"*20)
# ---------------

my_json_file_handle = open(file="log_report_4.json", mode='w')

import json
json.dump(my_dictionary, my_json_file_handle)

my_json_file_handle.close()

print("Created log_report_4.json. Please check")

print("#"*40, end="\n\n")
############################
