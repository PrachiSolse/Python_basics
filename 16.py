#Find the factorial of a number using a loop.
def factorial(n):
    if n<=0:
        return ("invalid Input")
    result=1
    for i in range(1,n+1):
        result*=i
    return result
print(factorial(5))


#Using math.factorial()
import math
print(math.factorial(5))

#Using Recursion
def fact_rec(n):
    if n<0:
        return("Invalid")
    if n in (0,1):
        return 1
    return n*fact_rec(n-1)
