l=[5,6,6,7,7,6,7,5]
k=2
i,j=0,0
mx=0
d={}
while(j<len(l)):
    if(len(d)<=k):
        d[l[j]]=d.get(l[j],0)+1
    
    if(len(d)>k):
        d[l[i]]-=1
        if(d[l[i]]==0):
            d.pop(l[i])
        i+=1
    if(len(d)==k):
        mx=max(mx,j-i+1)        
    j+=1
print(mx)