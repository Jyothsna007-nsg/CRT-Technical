n,p,q=5,5,5
for i in range(1,10):
    for j in range(1,10):
        if j<=p:
            print("*",end=" ")
        elif j>p and j<q:
             print("@",end=" ")
        elif j>=q:
            print("*",end=" ")
    print()
    if i<n:
        p-=1
        q+=1
    else:
        p+=1
        q-=1
