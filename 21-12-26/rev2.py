def fun(l,i):
    if i<0:
        return
    x=l[i]
    fun(l,i-1)
    l[len(l)-i-1]=x
    return 
l=[1,2,3]
fun(l,len(l)-1)
print(l)