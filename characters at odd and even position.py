s=input("Enter a string:")
print("\n Characters at odd positions:")
for i in range(0,len(s)):
    if i%2!=0:
        print(s[i],end=" ")
print("\n Characters at even positions:")
for i in range(0,len(s)):
    if i%2==0:
        print(s[i],end=" ")
        