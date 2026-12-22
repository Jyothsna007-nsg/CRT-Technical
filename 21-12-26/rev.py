def fun(l):
    if len(l)==0:
        return
    x=l.pop()
    fun(l)
    l.insert(0,x)
    return 
l=[1,2,3]
fun(l)
print(l)