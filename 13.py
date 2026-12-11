#Find the sum of the first n natural numbers.
def sum_num(n):
    total=0
    if n<0:
        print("invalid input")
    elif n>=0:
        for i in range(0,n+1):
            total=total+i
        print(total)

sum_num(-6)
