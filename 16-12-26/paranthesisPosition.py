s="[A[BC][DE]]"
pos=6
t=[]
for i in range(pos,len(s)):
    if(s[i]=='['):
        t.append(s[i])
    elif(s[i]==']'):
        t.pop()
        if(len(t)==0):
            x=i
            break
print(x)