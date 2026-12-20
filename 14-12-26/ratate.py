l=[1,2,3,4,5]
t=l[0]
for i in range(1,len(l)):
    if i==len(l)-1:
        l[i]=t
    else:
        l[i-1]=l[i]
print(l)