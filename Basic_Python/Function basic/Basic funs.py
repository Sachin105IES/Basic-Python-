# BASIC FUNCTIONN
# WHAT IS FUNCTION - FUNCTION IS A REUSABLE BLOCK THAT PERFORMS A SPECIFIC TASK 

# THIS PROGRAM CONTAINS MANY CONCEPTS SUCH AS BASIC FUNCTIONS, PARAMETERS, ARGUMENTS, AND DEFAULT ARGUMENTS.

def name (name = "Sachin"):
    print("Hello",name)
name()
name("karan")

# PARAMETERS AND ARGUMENTS PASS 
def add (a,b):
    print(a+b)
add (12,20)
add (32,25)
add (52,30)
add (22,50)

# RETURN STATEMENT ( VALUE RETUN KARTA HAI )
def add (a,b):
    return a+b
sum = add(24,58)
print(sum)
sum = add(24,58)+40
print(sum)

# BOOLEAN RETUNE KARNA 
def even(num):
    return num % 2 ==0
print(even(8))
print(even(9))

# NESTED FUNCTION CALL
def add (a,b):
    return a+b
def square(n):
    return n**2
x = square(add(4,6))
print(x)

# *args - means multiple value only one parameter store in tuple 
def marks (*marks):
    return marks
print(marks(11,55,88,66,44))
print(marks(11,55,12,54,87))

# add using *args final value does not store in tuple 
def add(*marks):
    total = 0
    for mark in marks : 
        total+=mark
    return total
print(add(12,23,52,45,82))
print(add(12,25,55,44,88))
print(add(12,27,56,40,85))
print(add(12,21,57,41,89))



