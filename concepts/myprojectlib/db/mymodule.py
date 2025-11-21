"""
In this file, we are keeping
- Variables
- functions
- classes
which we are planning to use it in other programs

This file is also called as PYTHON-MODULE or PYTHON-LIBRARY
"""

course = "Python"

def add(a, b):
    return a+b


class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary
    def get_employee_details(self):
        data = {"name": self.name, "salary": self.salary}
        return data
