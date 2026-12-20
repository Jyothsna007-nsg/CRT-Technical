s="abcdcbaaccba"
t="abca"
d={}
c=0
for i in t:
    d[i]=d.get(i,0)+1
i,j=0,0
while(j<len(s)):
    if(s[j] in d):
        d[s[j]]-=1
    if(j-i+1==len(t)):
        
        if(sum(d.values())==0):
            c+=1
        if(s[i] in d):
            d[s[i]]+=1
        i+=1
    j+=1
print(c)
