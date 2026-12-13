d={'M':1000,'CM':900,'D':500,'CD':400,'C':100,'XC':90,'L':50,'XL':40,'X':10,'IX':9,'V':5,'IV':4,'I':1}
s=input()
sum=0
for i in range(len(s)):
    if i!=len(s)-1:
        
       if d[s[i]]>=d[s[i+1]]:
            sum+=d[s[i]]
       else:
            sum-=d[s[i]]
    


a=s[-1]
sum+=d[a]
print(sum)