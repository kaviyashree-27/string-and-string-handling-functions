s=input("Enter a string:")
result=""
i=0
while i<len(s):
    char=s[i]
    i+=1
    num=""
    while i<len(s) and s[i].isdigit():
        num+=s[i]
        i+=1
        result+=char*int(num)
print(result)

