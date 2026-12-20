s1="((A/(B-C+D))*(E-A)*C)"
d={'-':1,'+':1,'*':2,'/':2,'^':3}
r=""
s=s1[::-1]
st=[]
for i in range(len(s)):
    if(s[i].isalnum()):
        r+=s[i]
    elif(s[i]==')'):
            st.append(s[i])
    elif(s[i]=='('):
        while(len(st)>0 and st[-1]!=')'):
            r+=st.pop()
        if(len(st)>0):
            st.pop()
    elif(s[i] in "+-*/^"):
        while(len(st)>0 and (st[-1]!=')')and(d[st[-1]]>=d[s[i]])  ):
                    r+=st.pop()
        st.append(s[i])
    
       

while(len(st)>0):
    r+=st.pop()
print(r[::-1])
    