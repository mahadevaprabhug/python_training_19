"""
logging library: TO capture log in text file
"""

"""
We can do 3 things using logging library
1. we can write to text file
2. we can make of predefined variables to capture information like timestamp
3. Can can easily categorize message oo INFO/DEBUG/WARNING/CRITICAL/ERROR
"""

print("Configure logging library")
print("-"*20)
# ---------------

import logging

logging.basicConfig(level=logging.DEBUG,
                    format='%(levelname)s : %(filename)s : %(asctime)s : %(message)s',
                    filename='my_program_log_file.log',
                    filemode='w')

mylogger = logging.getLogger("mylogger")

print("Configure logging library DONE, we can use mylogger to capture log messages in file insteand of using print() function")

print("#"*40, end="\n\n")
############################

print("Testing logging library")
print("-"*20)
# ---------------

mylogger.info("This is a test INFO message")
mylogger.debug('This is a test DEBUG message')
mylogger.warning('This is a test WARNING message')
mylogger.critical('This is a test CRITICAL message')
mylogger.error('This is a test ERROR message')

print("Test Messages are captured in my_program_log_file.log file, Please check")

print("#"*40, end="\n\n")
############################

print("Using my_logger in actual program")
print("-"*20)
# ---------------

try:
    mylogger.info("Reached try-block")
    mylogger.info("Opening file for writing..")
    my_file_handle = open(file=r"D:\some\wrong\file.txt", mode="w")
    mylogger.info("Opening file is successful")
except Exception as e:
    mylogger.info("Reached except-block")
    mylogger.info("Here we are handling error occurs while opening file")
    mylogger.error(f"We got error and details are : {e}")
else:
    mylogger.info("Reached else-block")
    mylogger.info("Writing to file")
    my_file_handle.write("Hi")
    my_file_handle.write("Hello")
    mylogger.info("File written successfully")
finally:
    mylogger.info("Reached finally-block")
    try:
        mylogger.info("Closing file")
        my_file_handle.close()
        mylogger.info("Closing file successfully")
    except Exception as e:
        mylogger.info("Reached except-block")
        mylogger.error(f"Not able to close file handle because we got error: {e}")

print("Program output is captured in my_program_log_file.log file, Please check")

print("#"*40, end="\n\n")
############################
