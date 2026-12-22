def fun(l,n):
    if n==1:
        return
    for i in range(n-1):
        if l[i]>l[i+1]:
            l[i],l[i+1]=l[i+1],l[i]
    fun(l,n-1)
l=[3,2,4,1]
fun(l,len(l))
print(l)