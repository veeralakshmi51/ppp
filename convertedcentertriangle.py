def convert_center_triangle(n):
    for i in range(n,0,-1):
        print(" "*(n-i) + "*"*(2*i-1))

convert_center_triangle(5)
