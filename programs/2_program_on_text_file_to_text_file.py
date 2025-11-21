"""
Rewrite 1st program with below changes

1st program is using readlines() method to read log file,
In this program use read() method to read log file.

then

produce log_report_2.txt.

content of log_report_2.txt is exactly same as log_report_1.txt

"""

print("Get data from sample_data.txt")
print("-"*20)
# ---------------

my_log_file_handle = open(file=r"sample_data.txt", mode="r")
log_file_content = my_log_file_handle.read()
my_log_file_handle.close()

print(log_file_content)

print("#"*40, end="\n\n")
############################

# ---------------
# Example
##############
# >>> log_file_content = "line1\nline2\nline3\nline4"
# >>> log_file_content.split("\n")
# ['line1', 'line2', 'line3', 'line4']
# >>> log_file_content.splitlines()
# ['line1', 'line2', 'line3', 'line4']
# >>>
############################

print("Making list of lines")
print("-"*20)
# ---------------

log_file_content = log_file_content.splitlines()
print(log_file_content)

print("#"*40, end="\n\n")
############################

print("Access each line and print using for-loop")
print("-"*20)
# ---------------

for each_line in log_file_content:
    print("Each Line:", each_line)

print("#"*40, end="\n\n")
############################


print("Filter and print only IP address lines")
print("-"*20)
# ---------------

for each_line in log_file_content:
    if each_line.startswith("123"):
        print("Each Line:", each_line)

print("#"*40, end="\n\n")
############################

print("Extract IP: 1-way: PARTIAL OUTPUT")
print("-"*20)
# ---------------

for each_line in log_file_content:
    if each_line.startswith("123"):
        ip = each_line[0:15]
        print(ip)

print("#"*40, end="\n\n")
############################

# ---------------
# Example
##############
# >>> # Exploring find() method
# >>> # Feature-1:
# >>> my_string = "WEL COME"
# >>> my_string.find("E") # Returns index of 1st occurrance of "E"
# 1
# >>> # Feature-2:
# >>> my_string = "WEL COME"
# >>> my_string.find("E", 3) # Dont start from beginning, Start from index-3 onwards
# 7
# >>> # Feature-3:
# >>> my_string = "WEL COME"
# >>> my_string.find("COME") # Returns index of "C"
# 4
# >>> # Feature-4:
# >>> my_string = "WEL COME"
# >>> my_string.find("XYZ") # returns -1 if not found
# -1
############################

print("Extract IP: 2-way")
print("-"*20)
# ---------------

for each_line in log_file_content:
    if each_line.startswith("123"):
        start_index = 0
        end_index = each_line.find(" ")
        ip = each_line[0:end_index]
        print(ip)

print("#"*40, end="\n\n")
############################

# ---------------
# Example:
##############
# >>> # Exploring split() method
# >>> # Feature-1:
# >>> my_string = "WEL COME"
# >>> my_string.split() # split by space, return splited values in list
# ['WEL', 'COME']
# >>> # Feature-2:
# >>> my_string = "WEL COME"
# >>> my_string.split("CO")
# ['WEL ', 'ME']
############################

print("Extract IP: 3-way")
print("-"*20)
# ---------------

for each_line in log_file_content:
    if each_line.startswith("123"):
        sp = each_line.split(" ")
        # print("splitted values:", sp)
        ip = sp[0]
        print(ip)

print("#"*40, end="\n\n")
############################

print("Extract DATE:")
print("-"*20)
# ---------------

for each_line in log_file_content:
    if each_line.startswith("123"):
        sp = each_line.split(" ")
        print("splitted values:", sp)
        ip = sp[0]

        raw_date = sp[3] # '[26/Apr/2000:00:23:51'
        start_index = 1
        end_index = raw_date.find(":")
        dt = raw_date[start_index:end_index]

        print(ip, dt, sep="\t")

print("#"*40, end="\n\n")
############################

print("Extract IP, DATE, URL:")
print("-" * 20)
# ---------------

for each_line in log_file_content:
    if each_line.startswith("123"):
        sp = each_line.split(" ")
        # print("splitted values:", sp)
        ip = sp[0]

        raw_date = sp[3]  # '[26/Apr/2000:00:23:51'
        start_index = 1
        end_index = raw_date.find(":")
        dt = raw_date[start_index:end_index]

        raw_url = sp[10] # '"http://www.jafsoft.com/asctortf/"'
        start_index = 1
        end_index = -1
        url = raw_url[start_index:end_index]

        print(ip, dt, url, sep="\t")

print("#" * 40, end="\n\n")
############################


print("Extract IP, DATE, URL and write to log_report_2.txt:")
print("-" * 20)
# ---------------

my_out_file_handle = open(file=r"log_report_2.txt", mode="w")

# Write heading
print("IP", "DATE", "URL", sep="\t", file=my_out_file_handle)

for each_line in log_file_content:
    if each_line.startswith("123"):
        sp = each_line.split(" ")
        # print("splitted values:", sp)
        ip = sp[0]

        raw_date = sp[3]  # '[26/Apr/2000:00:23:51'
        start_index = 1
        end_index = raw_date.find(":")
        dt = raw_date[start_index:end_index]

        raw_url = sp[10] # '"http://www.jafsoft.com/asctortf/"'
        start_index = 1
        end_index = -1
        url = raw_url[start_index:end_index]

        print(ip, dt, url, sep="\t", file=my_out_file_handle)


my_out_file_handle.close()

print("Created log_report_2.txt, Please check")

print("#" * 40, end="\n\n")
############################
