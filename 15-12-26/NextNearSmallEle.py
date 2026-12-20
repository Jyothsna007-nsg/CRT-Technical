l=[5,15,7,2,6,3,14,15,17,4]
r=[]
for i in range(len(l)):
    f=0
    for j in range(i+1,len(l)):
        if(l[j]<l[i]):
            r.append(l[j])
            f=1
            break
    if f==0:
        r.append(-1)
print(r)