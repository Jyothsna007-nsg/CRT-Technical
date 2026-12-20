l=[10,4,5,90,120,80]
r=[]
for i in range(len(l)):
    c=0
    for j in range(i-1,-1,-1):
        if(l[j]<l[i]):
            c+=1
        else:         
            break
    if c==0:
        r.append(1)
    else:
        r.append(c+1)
    
print(r)