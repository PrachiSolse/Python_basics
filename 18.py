#Count the vowels in a string
def vowels_cou():
    count=0
    a=input("Enter string: ")
    for i in a:
        if i in "aeiouAEIOU":
            count=count+1
    return count

print(vowels_cou())