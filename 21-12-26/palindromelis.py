def fun(l,i):
    if i<0:
        return x
    x.append(l[i])
    return fun(l,i-1)
x=[]
l=[1,2,3,2,1,3,2]
fun(l,len(l)-1)
if(x==l):
    print("palindrome")
else:
    print("Not Palindrome")