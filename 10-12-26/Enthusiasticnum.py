def fact(n):
    if n==0:
        return 1
    else:
        return n*fact(n-1)      
n=int(input())
s=0
n1=n
while n>0:
    d=n%10
    s+=fact(d)
    n//=10
if s==n1:
    print("Yes")
else:
    print("No")