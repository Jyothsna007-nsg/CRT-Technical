s1="*/A-B+CD*-EAC"
s=s1[::-1]
st=[]
for i in range(len(s)):
    if(s[i].isalnum()):
        st.append(s[i])
    elif(s[i] in "+-*/^"):
        x=st[-2]
        y=st[-1]
        st.pop()
        st.pop()
        st.append('('+y+s[i]+x+')')
    
       

print(''.join(st))
    