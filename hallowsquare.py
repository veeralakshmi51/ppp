def hollow_square(n):
    for i in range(1, n+1):
        list1=[]
        for j in range(1, n+1):
            if i in(1, n) or j in (1, n):
                list1.append("*")
            else:
                list1.append(" ")
        print(" ".join(list1))

hollow_square(10)



