s="ABC-D+/EA-*C*"
st=[]
for i in range(len(s)):
    if(s[i].isalnum()):
        st.append(s[i])
    elif(s[i] in "+-*/^"):
        x=st[-2]
        y=st[-1]
        st.pop()
        st.pop()
        st.append('('+x+s[i]+y+')')
    
       

print(''.join(st))
    