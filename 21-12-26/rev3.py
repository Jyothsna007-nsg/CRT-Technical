def fun(l,i,j):
    if i>=j:
        return l
    l[i],l[j]=l[j],l[i]
    return fun(l,i+1,j-1)
l=[5,4,1,2,6]
fun(l,0,4)
print(l)