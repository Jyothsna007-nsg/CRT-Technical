l=[5,14,9,14,2,3,6,4]
for k in range(len(l)):
    f=0
    for i in range(len(l)-k-1):
        if(l[i]>l[i+1]):
            l[i],l[i+1]=l[i+1],l[i]
            f=1
    if f==0:
        break 
    
print(l)