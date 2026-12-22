def fun(n,p):
    if n==0:
        return p
    return fun(n//10,p*(n%10))
print(fun(1234,1))