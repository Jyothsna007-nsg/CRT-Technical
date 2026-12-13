s="abcba"
i=0
j=len(s)-1
f=0
while i<j:
    if s[i]==s[j]:
        i+=1
        j-=1
    else:
        print("not Palindrome")
        f=1
        break
if f==0:
    print("palindrome")