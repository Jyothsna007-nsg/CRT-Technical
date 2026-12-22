def fun(l,i):
    if i==len(l):
        return x
    if l[i] not in x:
        x.append(l[i])
    return fun(l,i+1)
x=[]
l=[1,1,3,3,5,4,4]
fun(l,0)
print(x)