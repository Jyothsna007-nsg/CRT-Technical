global top
top=-1
def push(n):
    if top==len(l)-1:
        print("Overflow")
    else:
        top+=1
        l[top]=n
        print(top,l[top])
def pop():
    if top==-1:
         print("Underflow")
    else:
        print(top,l[top])
        top-=1
def seek():
    return top
def top():
    return l[top]
def display():
    for i in range(0,top+1):
        print(l[i])
def remove(n):
    for i in range(top):
        if l[i]==n:
            p=i
    t=l[p]
    for i in range(p,top+1):
        if i==top:
            l[i]=t
        else:
            l[i-1]=l[i]
    print(top,l[top]) 
    top-=1
l=[0]*15 
         