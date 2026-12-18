# WAP  givrn an integer n, return True if it is a power of 2 , otherwise return False 

# using while loop 

n = int(input("Enter the number :"))
if n<=0:
    print("False")
while n%2==0:
    n//=2
if n==1:
    print("True")
else:
    print("False")

# Using function 
def ispowerof2(m) :
    if m<=0:
        return False 
    while m%2==0:
        m//=2
    return m==1
          
print(ispowerof2(10))

# using Recursion
def ispoweroftwo(n):
    # Base case
    if n<=0:
        return False
    if n==1:
        return True
    if n%2!=0:
        return False
    # Recursive case 
    return ispowerof2(n//2)

print(ispowerof2(16))






