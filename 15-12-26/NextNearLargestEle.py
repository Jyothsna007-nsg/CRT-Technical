l=[5,1,6,2,3,7,5,10,15,2,5]
r=[]
for i in range(len(l)):
    f=0
    for j in range(1,len(l)):
        if(l[j]>l[i]):
            r.append(l[j])
            f=1
            break
    if f==0:
        r.append(-1)
print(r)