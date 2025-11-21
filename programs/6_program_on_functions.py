"""
Program on functions:
"""

"""
Requirements:
1. we want to process multiple log files
2. extracted info, sometimes we may need to text file or json file
"""

"""
Our Plan:

- Writing one function which take log_file_path as an argument,
    then it will read log file content then it will extract information
    then it will return extracted information in dictionary.

- Writing second function which takes 2 arguments, one is extracted info in dictionary
    then other one is output_text_file_path

- Writing third function which takes 2 arguments, one is extracted info in dictionary
    then other one is output_json_file_path
"""

print("""
- Writing one function which take log_file_path as an argument,
    then it will read log file content then it will extract information
    then it will return extracted information in dictionary.
""")
print("-"*20)
# ---------------

def log_process_function(log_file_path):
    """
    function which take log_file_path as an argument,
    then it will read log file content then it will extract information
    then it will return extracted information in dictionary
    :param log_file_path:
    :return extracted_info_dictionary:
    """
    # Get data from log file
    my_log_file_handle = open(file=log_file_path, mode='r')
    log_file_content = my_log_file_handle.read() # Entire data is in one-string
    my_log_file_handle.close()

    # making list of lines
    list_of_lines = log_file_content.splitlines()

    # Extract info and write to dictionary
    my_dictionary = {}
    key = 0
    for each_line in list_of_lines:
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
    return my_dictionary

print("#"*40, end="\n\n")
############################

print("Testing log_process_function")
print("-"*20)
# ---------------

received_data = log_process_function(log_file_path="sample_data.txt")
print(received_data)

print("#"*40, end="\n\n")
############################

print("""
- Writing second function which takes 2 arguments, one is extracted info in dictionary
    then other one is output_text_file_path
""")
print("-"*20)
# ---------------

def write_to_text_file(data_in_dictionary, output_text_file_path):
    """
    function which takes 2 arguments, one is extracted info in dictionary
    then other one is output_text_file_path
    :param data_in_dictionary:
    :param output_text_file_path:
    :return:
    """

    my_output_file_handle = open(file=output_text_file_path, mode='w')

    print("IP", "DATE", "URL", sep="\t", file=my_output_file_handle)

    for each_value_tuple in data_in_dictionary.values():
        # 1-way
        # ip = each_value_tuple[0]
        # dt = each_value_tuple[1]
        # url = each_value_tuple[2]
        # print(ip, dt, url, sep="\t", file=my_output_file_handle)

        # 2-way: UNPACKING
        print(*each_value_tuple, sep="\t", file=my_output_file_handle)
    my_output_file_handle.close()

print("#"*40, end="\n\n")
############################

print("Testing write_to_text_file function")
print("-"*20)
# ---------------

write_to_text_file(received_data, "log_report_6.txt")
print("Created 'log_report_6.txt', Please check the output file")

print("#"*40, end="\n\n")
############################

print("""
- Writing third function which takes 2 arguments, one is extracted info in dictionary
    then other one is output_json_file_path
""")
print("-"*20)
# ---------------

def write_to_json_file(data_in_dictionary, output_json_file_path):
    """
    function which takes 2 arguments, one is extracted info in dictionary
    then other one is output_json_file_path
    :param data_in_dictionary:
    :param output_json_file_path:
    :return:
    """
    my_json_file_handle = open(file=output_json_file_path, mode='w')

    import json
    json.dump(received_data, my_json_file_handle) # dump() is write function

    my_json_file_handle.close()

print("#"*40, end="\n\n")
############################

print("Testing write_to_json_file function")
print("-"*20)
# ---------------

write_to_json_file(received_data, "log_report_7.json")
print("Created 'log_report_7.json', Please check the output file")

print("#"*40, end="\n\n")
############################


# ---------------
# Example:
#############
# log_file_content = "line1\nline\nline3"
# log_file_content.split("\n")
# ['line1', 'line', 'line3']
# log_file_content.splitlines()
# ['line1', 'line', 'line3']
############################

# ---------------
# Example:
#############
# >>> my_dictionary={}
# >>> my_dictionary[0] = ('ip', 'dt', 'url')
# >>> my_dictionary
# {0: ('ip', 'dt', 'url')}
# >>> my_dictionary[1] = ('ip', 'dt', 'url')
# >>> my_dictionary
# {0: ('ip', 'dt', 'url'), 1: ('ip', 'dt', 'url')}
############################

# ---------------
# Example:
#############
# >>> data_in_dictionary = {0: ('ip', 'dt', 'url'), 1: ('ip', 'dt', 'url')}
# >>> data_in_dictionary.values()
# dict_values([('ip', 'dt', 'url'), ('ip', 'dt', 'url')])
############################
