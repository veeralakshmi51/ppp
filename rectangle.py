def rectangle(rows,cols):
    for i in range(1, rows+1):
        for j in range(1,cols+1):
            if i in (1,rows) or j in (1,cols):
                print("*",end="")
            else:
                print(" ",end="")

        print()

rectangle(4,8)
