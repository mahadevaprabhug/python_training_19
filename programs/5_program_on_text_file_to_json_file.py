"""
Get data from log_report_1.txt

then

extract
IP
DATE
URL

then

create a list

then

write to log_report_5.json

Expected list:
-------------------
my_list = [
    ('123.123.123.123' , '26/Apr/2000' , 'http://www.jafsoft.com/asctortf/'),
    ('123.123.123.123' , '26/Apr/2000' , 'http://search.netscape.com/Computers/Data_Formats/Document/Text/RTF'),
    ('123.123.123.123' , '26/Apr/2000' , 'http://www.jafsoft.com/asctortf/'),
    ('123.123.123.123' , '26/Apr/2000' , 'http://www.jafsoft.com/asctortf/'),
    ('123.123.123.123' , '26/Apr/2000' , 'http://www.jafsoft.com/asctortf/'),
    ('123.123.123.123' , '26/Apr/2000' , 'http://www.jafsoft.com/asctortf/')
]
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

# ---------------
# Example
#############
# >>> L = []
# >>> t = ('ip', 'dt', 'url')
# >>> L.append(t)
# >>> L
# [('ip', 'dt', 'url')]
# >>> L.append(t)
# >>> L
# [('ip', 'dt', 'url'), ('ip', 'dt', 'url')]
# >>>
############################

print("Extract and keep it in list")
print("-"*20)
# ---------------

my_list = []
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
        my_list.append(each_line_tuple)


print(my_list)

print("#"*40, end="\n\n")
############################

print("write to log_report_5.json")
print("-"*20)
# ---------------

my_json_file_handle = open(file="log_report_5.json", mode='w')

import json
json.dump(my_list, my_json_file_handle)

my_json_file_handle.close()

print("Created log_report_5.json. Please check")

print("#"*40, end="\n\n")
############################
