def pattern1(n):
    for i in range(n):
        for j in range(n):
            print("*",end=" ")
        print()
def pattern2(n):
    for i in range(1,n+1):
        for j in range(i):
            print("*",end=" ")
        print()
def pattern3(n):
    for i in range(1,n+1):
        for j in range(1,i+1):
            print(j,end=" ")
        print()
def pattern4(n):
    for i in range(1,n+1):
        for j in range(1,i+1):
            print(i,end=" ")
        print()
def pattern5(n):
    for i in range(n,0,-1):
        for j in range(i):
            print("*",end=" ")
        print()       
def pattern6(n):
    for i in range(n,0,-1):
        for j in range(1,i+1):
            print(j,end=" ")
        print()
def pattern7(n):
    for i in range(n):
        for j in range(n-i-1):
            print(' ',end=' ')
        for j in range(2*i+1):
            print("*",end=' ')
        for j in range(n-i-1):
            print(' ',end=' ')
        print()
def pattern8(n):
    for i in range(n):
        for j in range(i):
            print(' ',end='')
        for j in range(2*n-2*i-1):
            print("*",end='')
        for j in range(i):
            print(' ',end='')
        print()
def pattern9(n):
    for i in range(n):
        for j in range(n-i-1):
            print(' ',end='')
        for j in range(2*i+1):
            print("*",end='')
        for j in range(n-i-1):
            print(' ',end='')
        print()
    for i in range(n):
        for j in range(i):
            print(' ',end='')
        for j in range(2*n-2*i-1):
            print("*",end='')
        for j in range(i):
            print(' ',end='')
        print()
def pattern10(n):
    for i in range(1,n+1):
        for j in range(i):
            print("*",end=" ")
        print()
    for i in range(n-1,0,-1):
        for j in range(i):
            print("*",end=" ")
        print()
def pattern11(n):
    start = 1
    for i in range(n):
        if i%2==0 :
            start = 1
        else:
            start = 0
        for j in range(i+1):
            print(start,end=' ')
            start = 1 - start
        print()
def pattern12(n):
    space = 2*(n-1)
    for i in range(1,n+1):
        for j in range(1,i+1):
            print(j,end='')
        for j in range(space):
            print(" ",end='')
        space = space - 2
        for j in range(i,0,-1):
            print(j,end='')
        print()
def pattern13(n):
    num = 1
    for i in range(1,n+1):
        for j in range(1,i+1):
            print(num,end=' ')
            num = num + 1
        print()
def pattern14(n):
    for i in range(n):
        for j in range(i+1):
            print(chr(65+j),end=' ')
        print()
def pattern15(n):
    for i in range(n):
        for j in range(n-i):
            print(chr(65+j),end=' ')
        print()
def pattern16(n):
    for i in range(n):
        char = chr(65+i)
        for j in range(i+1):
            print(char,end=' ')
        print()
def pattern17(n):
    for i in range(n):
        breakpoint = (2*i+1) / 2
        for j in range(n-i-1):
            print(' ',end='')
        for j in range(2*i+1):
            if j <= breakpoint:
                print(chr(65+j),end='')
            else:
                print(chr(65+2*i-j),end='')
        print()
n = int(input("Enter no.of rows:"))
pattern17(n)