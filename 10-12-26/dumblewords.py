n=int(input())
a=list(map(int,input().split(" ")))
s=0
s1=0
for i in range(n-1):
    if a[i]>a[i+1]:
        s+=a[i]
    else:
        s1+=a[i]
print(s*s1)    