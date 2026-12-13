def prime(n):
    f=0
    for i in range(2,int(n**0.5)+1):
        if(n%i==0):
            f=1
            break
    if f==0:
        return True
    else:
        return False
c = 0
n = int(input())
d1 = len(str(n))
n1 = n
while True:
    if prime(n):
        c += 1
        d = n % 10
        n = n // 10 + d * (10 ** (d1 - 1))
    else:
        break
    
    if n == n1:
        break
if c == d1:
    print("Circular Prime")
else:
    print("No")
