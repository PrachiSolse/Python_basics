#Build a simple calculator (+, -, *, /) using match case.
def sim_cal(a,b):
    c=int(input("\n1 for +\n2 for -\n3 for *\n4 for /\nChoose your operation: "))
    match c:
        case 1:
            return(a+b)
        case 2:
            return(a-b)
        case 3:
            return(a*b)
        case 4: 
            return(a/b)
        case _:
            return("Invalid input")

print(sim_cal(4,3))