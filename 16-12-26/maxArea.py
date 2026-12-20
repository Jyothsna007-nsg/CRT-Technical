l=[2,8,4,9,5,1,6]
r=[]
for i in range(len(l)):
    lc,rc=0,0
    for j in range(i-1,-1,-1):
        if(l[j]>l[i]):
            lc+=1
        else:
            break
    for k in range(i+1,len(l)):
            if(l[k]>l[i]):
                rc+=1
            else:
                break
    r.append(l[i]*(lc+rc+1))
print(max(r))
    