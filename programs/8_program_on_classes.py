"""
Since we have more than one function for log process activity,
we can use class to keep all functions related to log process activity.
"""

"""
How we want our final LogProcessClass?

l1 = LogProcessClass("sample_data.txt")
extracted_data = l1.get_all_extracted_data() # {0:(), 1:(), 2:()}
l1.to_txt("log_report_8.txt")
l1.to_json("log_report_9.json")

l2 = LogProcessClass("sample_data_2.txt")
extracted_data = l2.get_all_extracted_data() # {0:(), 1:(), 2:()}
l2.to_txt("log_report_8.txt")
l2.to_json("log_report_9.json")
"""

print("Writing LogProcessClass")
print("-"*20)
# ---------------

class LogProcessClass:
    def __init__(self, log_file_name):
        # We can keep log_file_name inside the object
        # self.log_file_name = log_file_name
        # OR
        # We can keep data inside the object
        my_log_file_handle = open(file=log_file_name, mode="r")
        self.log_file_content = my_log_file_handle.readlines()
        my_log_file_handle.close()

    def get_all_extracted_data(self):
        my_dictionary = {}
        key = 0
        for each_line in self.log_file_content:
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

    def to_txt(self, output_text_file_path):

        my_output_file_handle = open(file=output_text_file_path, mode='w')

        print("IP", "DATE", "URL", sep="\t", file=my_output_file_handle)

        data_in_dictionary = self.get_all_extracted_data()

        for each_value_tuple in data_in_dictionary.values():
            # 1-way
            # ip = each_value_tuple[0]
            # dt = each_value_tuple[1]
            # url = each_value_tuple[2]
            # print(ip, dt, url, sep="\t", file=my_output_file_handle)

            # 2-way: UNPACKING
            print(*each_value_tuple, sep="\t", file=my_output_file_handle)
        my_output_file_handle.close()

    def to_json(self, output_json_file_path):
        my_json_file_handle = open(file=output_json_file_path, mode='w')

        data = self.get_all_extracted_data()

        import json
        json.dump(data, my_json_file_handle)  # dump() is write function

        my_json_file_handle.close()


print("#"*40, end="\n\n")
############################

print("Testing LogProcessClass")
print("-"*20)
# ---------------

l1 = LogProcessClass("sample_data.txt")
extracted_data = l1.get_all_extracted_data()
print(extracted_data, end="\n\n")

l1.to_txt("log_report_8.txt")
print("log_report_8.txt created, please check", end="\n\n")

l1.to_json("log_report_9.json")
print("log_report_9.json created, please check", end="\n\n")

print("#"*40, end="\n\n")
############################
