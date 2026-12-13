n=int(input())
a=list(map(int,input().split(" ")))
def lcm(a,b):
    return (a*b)//gcd(a,b)
def gcd(a,b):
    if b==0:
        return a
    else:
        return gcd(b,a%b)
l=a[0]
for i in range(1,n):
    l=lcm(l,a[i])
print(l)