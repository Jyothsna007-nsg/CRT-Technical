l=[1,1,0,0,1,0,1,0,1,1,1,0,0,1,1,1,0,0,1]
k=2
m=0
c=0
i,j=0,0
while(j<len(l)):
    if l[j]==0:
        c+=1
    if c>k:
        if(l[i]==0):
            c-=1
        i+=1
    if c<=k:
        m=max(m,j-i+1)
    j+=1
print(m)