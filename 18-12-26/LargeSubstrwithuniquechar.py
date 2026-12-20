s="aabcdabdccabd"
i,j,mx=0,0,0
d={}
while(j<len(s)):
    if s[j] not in d:
        d[s[j]]=1
    else:
        while(s[j] in d):
            d.pop(s[i])
            i+=1
    d[s[j]]=1
    mx=max(mx,j-i+1)
    j+=1
print(mx)
    
    
        
        
