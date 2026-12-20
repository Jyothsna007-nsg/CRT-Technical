l=[3,-1,-2,12,-3,0,4,1,-1,2,-3,4]
k=3
t=[]
r=[]
i,j=0,0
while(j<len(l)):
    if l[j]<0:
        t.append(l[j])
    if(j-i+1==k):
        if(len(t)==0):
            r.append(0)
        else:
            r.append(t[0])
            if l[i]==t[0]:
                t.pop(0)
        i+=1
    j+=1
print(r)