import sys

input = sys.stdin.readline

def fun(a, b, c):

    if (b == 1):
        return a % c 
    else:
        if (b % 2 == 0):
            n = fun(a, b // 2, c)
            n = n * n % c
        else:
            n = (fun(a, b - 1, c) * a % c) % c
    return n

a, b, c = map(int, input().split())

print(fun(a, b, c))