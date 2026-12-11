#Find the largest of three numbers.
def largest_of_3(a,b,c):
    if a==b==c:
        return("Equal")
    elif a>=b and a>=c:
        return(a)
    elif b>=a and b>=c:
        return(b)
    elif c>=a and c>=b:
        return(c)

print(largest_of_3(8,8,12))