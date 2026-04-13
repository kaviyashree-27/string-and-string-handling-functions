s=input("Enter password:")
has_space=False
has_digits=False
has_lower=False
has_digit=False
has_upper=False
has_lower=False
has_special=False
has_space=False
if len(s)<8 or len(s)>15:
    print("Invalid password")
else:
    for ch  in s:
        if ch==' ':
            has_space=True
        elif '0'<=ch<='9':
            has_digits=True
        elif 'a'<=ch<='z':
            has_lower=True
        elif 'A'<=ch<='Z':
            has_upper=True
        elif ch in"@#$%&*||!":
            has_special=True
    if (not has_space and has_digit and has_lower and has_upper and has_special):
        print("Invalid password")
    else:
        print("Valid password")

