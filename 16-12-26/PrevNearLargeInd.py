l=[13,5,7,6,10,11,20,18,19]
t=[]
r=[]
i=0
while(i!=len(l)):
    while(len(t)!=0 and l[t[-1]]<=l[i]):
            t.pop()
    if(len(t)==0):
        r.append(i-(-1))
        t.append(i)
    elif(l[t[-1]]>l[i]):
        r.append(i-t[-1])
        t.append(i)
    i+=1
print(r)