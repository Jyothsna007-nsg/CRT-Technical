l=[2,1,4,3,0,0,1,2,3,5]
s=0
k=4

m=0
for i in range(k):
    s+=l[i]
m=max(m,s)
for i in range(k,len(l)):
    s+=l[i]-l[i-k]
    m=max(m,s)
print(m)