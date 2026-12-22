def fun(l,i,t):
    if i<0 :
        return 0
    if(l[-1]<=t  ):
        return i
    
    return fun(l,i-1,t)
        
l=[2,5,7,9]
t=4
r=fun(l,len(l)-1,t)
l.insert(r+1,t)
print(l)