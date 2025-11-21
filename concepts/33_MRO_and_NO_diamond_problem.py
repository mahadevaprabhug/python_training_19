"""
MRO: Method Resolution Order.
And
In Python, We will NOT face any diamond problem in multiple inheritance.
This is taken care using MRO.
"""

print("Diamond Class: ")
print("-"*20)
# ---------------

class A:
    def add(self):
        pass

class B(A):
    pass

class C(A):
    pass

class D(B, C):
    pass

print("#"*40, end="\n\n")
############################

print("Create object of 'D' class and call method add() ")
print("-"*20)
# ---------------

e1 = D()
e1.add()

print("#"*40, end="\n\n")
############################

print("MRO: Order in which it will look for that method add()")
print("-"*20)
# ---------------

print(D.mro())
# [<class '__main__.D'>, <class '__main__.B'>, <class '__main__.C'>, <class '__main__.A'>, <class 'object'>]

print("#"*40, end="\n\n")
############################

