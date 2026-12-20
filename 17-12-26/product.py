l=[2,1,4,3,1,2,3,5]
p=1
k=4

r=[]
for i in range(k):
    p*=l[i]
r.append(p)
for i in range(k,len(l)):
    p*=l[i]/l[i-k]
    r.append(p)
print(r)