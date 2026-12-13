c=[]

r=[]
s="A128BC62DF5"
for i in range(len(s)):
    if(s[i].isalpha()):
        c.append(s[i])
c.reverse()
j=0
i=0
while(i<len(s)):
    if(s[i].isalpha()):
        r.append(c[j])
        j+=1
        i+=1
    else:
        n=""
        while(i < len(s)and s[i].isdigit()  ):
            n+=s[i]
            i+=1
        n=n[::-1]
        r.append(n)
print("".join(r))
    