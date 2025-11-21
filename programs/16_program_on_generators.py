"""
We are rewriting 6th program on functions
using generators.

Generators: We can create objects/values whenever we need, instead of storing all values in any
collections like list/tuple etc. Basically to save memory wherever is possible. Generator is
one time generate values/objects only, we can't regenerate values
if we want all the values more than one time
"""

print("""
Writing log_process_function using generators.
""")
print("-"*20)
# ---------------

def generator_log_process_function(log_file_path):
    # Get data from log file
    my_log_file_handle = open(file=log_file_path, mode='r')
    log_file_content = my_log_file_handle.read() # Entire data is in one-string
    my_log_file_handle.close()

    # making list of lines
    list_of_lines = log_file_content.splitlines()

    # Extract info and write to dictionary
    # my_dictionary = {}
    # key = 0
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
            yield each_line_tuple

    #         my_dictionary[key] = each_line_tuple
    #         key = key + 1
    # return my_dictionary

print("#"*40, end="\n\n")
############################

print("Calling generator_log_process_function")
print("-"*20)
# ---------------

generator_object = generator_log_process_function("sample_data.txt")
print("generator_object:", generator_object, end="\n\n")
print("It is only object reference, NO single value created as of now")

print("#"*40, end="\n\n")
############################

print("""
Writing to text file, here below function will take values from Generator object
""")
print("-"*20)
# ---------------

def write_to_text_file(gen_object, output_text_file_path):

    my_output_file_handle = open(file=output_text_file_path, mode='w')

    print("IP", "DATE", "URL", sep="\t", file=my_output_file_handle)

    for each_value_tuple in gen_object:
        print(*each_value_tuple, sep="\t", file=my_output_file_handle)
    my_output_file_handle.close()

print("#"*40, end="\n\n")
############################

print("""
Calling write_to_text_file function, passing generator object
""")
print("-"*20)
# ---------------

received_generator_object = generator_log_process_function(r"sample_data.txt")
write_to_text_file(received_generator_object, 'log_report_10.txt')
print("Created 'log_report_10.txt' file")

print("#"*40, end="\n\n")
############################


