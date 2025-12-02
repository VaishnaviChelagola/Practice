import math
def countDigits(n):
    count = 0
    num = n
    while n > 0:
        last_digit = n%10
        if num%last_digit == 0:
            count = count + 1
        n = n//10       
    return count
def divisors(n):
    l = []
    rootN = int(math.sqrt(n))
    l.append(rootN)
    for i in range(1,rootN):
        if  n%i == 0:
            l.append(i)
            if n//i != i:
                l.append(n//i)
    l.sort()
    print(l)
def prime(n):
    count = 0
    rootN = int(math.sqrt(n))
    for i in range(1,rootN+1):
        if  n%i == 0:
            count += 1
            if n//i != i:
                count += 1
    if count == 2:
        print("yes")
    else:
        print("no")

n = int(input())
prime(n)

