l=[2,1,6,-1,2,-3,-4,-1]
p=[]
p[0]=l[0]
for i in range(1,len(l)):
    p[i]=p[i-1]+l[i]
q=[4,7]
print(p[7]-p[4])