#Find the larger of two numbers
def larger(n,m):
    if n>m:
        return f"{n} is greater than {m}"
    else:
        return f"{m} is greater than {n}"

print(larger(5,5))