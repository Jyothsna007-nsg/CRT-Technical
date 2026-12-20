l=[3,5,1,2,0,0,1,3,4,0]
r=[]
k=3

for i in range(len(l)-k+1):
    x=0
    for j in range(i,i+k):
        x+=l[j]
    r.append(x)
print(r)