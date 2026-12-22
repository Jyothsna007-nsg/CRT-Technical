def fun(l,t):
    if(len(l)==0):
        r.append(sum(t))
        return 
    t1=t.copy()
    t2=t.copy()
    t1.append(l[0])
    l=l[1:]
    fun(l,t1)
    fun(l,t2) 
    return 
l=[1,2,3]
t=[]
r=[]
fun(l,t)
print(r)