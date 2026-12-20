l=[1,1,1,2,3,1,4,1,1,1,1,2]
k=5
s=0
c=0
m=0
i,j=0,0
while(j<len(l)):
    s+=l[j]
    while s>k:
        s-=l[i]
        i+=1
    if s<=k:     
        if s==k:
           m=max(m,j-i+1)
        j+=1
print(m)
    
        

