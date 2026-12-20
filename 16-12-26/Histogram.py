l=[2,9,6,7,1,4,3,7]
t=[]
t1=[]
mx=0
for i in range(len(l)):
    while len(t)>0 and l[i]<=t[-1]:
        h=t[-1]
        if len(t1)==1:
            mx=max(mx,h*i)
        else:
            mx=max(mx,h*(i-t1[-2]-1))
        t.pop()
        t1.pop()
    if len(t)==0 or t[-1]<l[i]:
        t1.append(i)
        t.append(l[i])
while len(t)>0:
    h=t.pop()
    t1.pop()
    if len(t1)==0:
        w=len(l)
    else:
        w=len(l)-t1[-1]-1
    mx=max(mx,h*w)
print(mx)