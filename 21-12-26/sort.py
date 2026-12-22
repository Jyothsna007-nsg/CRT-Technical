def fun(l,t):
    if(len(l)==0 or l[-1]<=t  ):
        l.append(t)
        return
    if(l[-1]>t):
        x=l.pop(-1)
        fun(l,t)
        fun(l,x)
        return
l=[2,5,7,9]
t=4
r=fun(l,t)
print(l)