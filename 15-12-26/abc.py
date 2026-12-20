l=[1,2,3,4,5]
r=[]
for i in range(len(l)):
    x=0
    for j in range(i,len(l)):
       x+=l[j]
    r.append(x)
print(r)