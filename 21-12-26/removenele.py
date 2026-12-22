def fun(l,i,n):
    if i==len(l):
        return 
    if i+1==n:
        print(l[i])
    return fun(l,i+1,n)
l=[1,2,3,4,5]
fun(l,0,3)