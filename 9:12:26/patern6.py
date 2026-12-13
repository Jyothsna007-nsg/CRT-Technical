for i in range(1,4):
    for j in range(1,6):
        if j<=i-1 or i+j>6:
            print(" ",end=" ")
        else:
            print("*",end=" ")
    print()
    