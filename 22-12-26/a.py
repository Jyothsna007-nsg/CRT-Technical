def fun(s,i):
    if(len(s)==i):
        r.append(s)
        return 
    s1=s.replace(s[i],s[i].lower())
    s2=s.replace(s[i],s[i].upper())
    i+=1
    fun(s1,i)
    fun(s2,i) 
    return 
s="abcD"
r=[]
fun(s,0)
print(r)
