l=[5,14,9,14,2,3,6,4]
for i in range(len(l)):
    
    for j in range(i+1,len(l)):
        if(l[j]<l[i]):
            l[i],l[j]=l[j],l[i]
            
    
print(l)