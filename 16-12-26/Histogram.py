l=[6,2,5,6,1,5,4]
mx=0
t=[]
for i in range(len(l)+1):
    if(i==len(l)):
        h=0
    else:
        h=l[i]
        while(len(t)!=0 and h<l[t[-1]]):
            ht=l[t.pop()]
            if(len(t)==0):
                w=i
            else:
                w=i-t[-1]-1
            area=ht*w
            mx=max(mx,area)
        t.append(i)
print(mx)