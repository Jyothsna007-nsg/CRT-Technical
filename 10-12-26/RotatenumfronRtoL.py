n=int(input())
a=list(str(n))
x=a.pop(0)
a.append(x)

print(''.join(a))