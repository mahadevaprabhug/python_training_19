"""
multithreading:
When we run any program, it will create ONE-PROCESS and execute
To speedup the execution, we can split one-program(ONE-PROCESS) into multiple-pieces(multiple threads)
and we can execute.

In python, multithreading is not parallel

When multithreading is useful?
    - when we are doing I/O like file/db etc operations
    due to some reason thread will waiting for some resources.
    During that waitin time, interpreter will execute another thread.

    So can utilize waiting time of other threads if we use multithreading

Use, multiprocessing for complete parallel execution
"""

print("WITHOUT using multithreading")
print("-"*20)
# ---------------

import time

start = time.time()

def my_square_function(my_list):
    for i in my_list:
        print("Square:", i*i)

def my_cube_function(my_list):
    for i in my_list:
        print("Cube:", i*i*i)

L = [10, 20, 30, 40, 50]
my_square_function(L)
my_cube_function(L)

end = time.time()
print("Total time:", end-start)

print("#"*40, end="\n\n")
############################

print("USING multithreading")
print("-"*20)
# ---------------

import time

start = time.time()

def my_square_function(my_list):
    for i in my_list:
        print("Square:", i*i)

def my_cube_function(my_list):
    for i in my_list:
        print("Cube:", i*i*i)

L = [10, 20, 30, 40, 50]

from threading import Thread

thread_1 = Thread(target=my_square_function, args=(L,))
thread_2 = Thread(target=my_cube_function, args=(L,))

# Start both the threads
thread_1.start()
thread_2.start()
# start() will just start execution, but it will not wait for each thread completes its executions

# wait till both threads completes its execution
thread_1.join()
thread_2.join()

end = time.time()
print("Total time:", end-start)

print("#"*40, end="\n\n")
############################


print("WITH DELAY: WITHOUT using multithreading")
print("-"*20)
# ---------------

import time

start = time.time()

def my_square_function(my_list):
    for i in my_list:
        print("Square:", i*i)
        time.sleep(0.1)

def my_cube_function(my_list):
    for i in my_list:
        print("Cube:", i*i*i)
        time.sleep(0.1)

L = [10, 20, 30, 40, 50]
my_square_function(L)
my_cube_function(L)

end = time.time()
print("Total time:", end-start)

print("#"*40, end="\n\n")
############################

print("WITH DELAY: USING multithreading")
print("-"*20)
# ---------------

import time

start = time.time()

def my_square_function(my_list):
    for i in my_list:
        print("Square:", i*i)
        time.sleep(0.1)

def my_cube_function(my_list):
    for i in my_list:
        print("Cube:", i*i*i)
        time.sleep(0.1)

L = [10, 20, 30, 40, 50]

from threading import Thread

thread_1 = Thread(target=my_square_function, args=(L,))
thread_2 = Thread(target=my_cube_function, args=(L,))

# Start both the threads
thread_1.start()
thread_2.start()
# start() will just start execution, but it will not wait for each thread completes its executions

# wait till both threads completes its execution
thread_1.join()
thread_2.join()

end = time.time()
print("Total time:", end-start)

print("#"*40, end="\n\n")
############################
