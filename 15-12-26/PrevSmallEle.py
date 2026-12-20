l=[5,6,14,19,16,24,1,2,19]
r=[]
for i in range(len(l)):
    f=0
    for j in range(i-1,-1,-1):
        if(l[j]<l[i]):
            r.append(l[j])
            f=1
            break
    if f==0:
        r.append(-1)
print(r)