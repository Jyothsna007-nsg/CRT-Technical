a="apple banana mango"
b="banana fruits mango"

c=[]
a=a.split(' ')
b=b.split(' ')
for i in a:
    if i not in c:
        c.append(i)
    else:
        c.remove(i)
for i in b:
    if i not in c:
        c.append(i)
    else:
        c.remove(i)
print(' '.join(c))
