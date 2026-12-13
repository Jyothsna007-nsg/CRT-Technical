s1="stops"
s2="stops"
d={}
f=0
for i in s1:
    d[i]=d.get(i,0)+1
for i in s2:
        d[i]=d.get(i,2)-1
for i in d.keys():
    if d[i]!=0:
        f=1
        break
if f==0:
    print("Anagram")
else:
    print("Not Anagram")
