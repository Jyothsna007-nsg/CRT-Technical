l=[5,2,2,1,5,2,3,5,5]
k=10
s=0
c=0
i,j=0,0
while(j<len(l)):
    s+=l[j]
    while s>k:
        s-=l[i]
        i+=1
    if s<=k:
        j+=1
        if s==k:
           print(l[i:j])
    
        

