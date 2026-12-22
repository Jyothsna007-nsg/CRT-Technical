def fun(l,i):
    if i==len(l):
        return x
    if l[i]%2!=0:
        x.append(l[i])
    return fun(l,i+1)
x=[]
l=[1,2,3,4,5]
fun(l,0)
print(x)