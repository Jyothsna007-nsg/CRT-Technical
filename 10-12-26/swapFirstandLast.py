# Enter your code here. Read input from STDIN. Print output to STDOUT
n=int(input())
a=list(str(n))
x=a[0]
a[0]=a[-1]
a[-1]=x
y=int(''.join(a))
print(y)


