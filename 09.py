#Check whether a number is positive, negative, or zero.
def pos_neg(n):
    if n==0:
        return("Zero")
    elif n>0:
        return("Positive")
    else:
        return("Negative")

print(pos_neg(0))