import sys

input = sys.stdin.readline

def fun(a,x,y,n):
    flag = a[y][x]

    for i in range(y, y + n):
        for j in range(x, x + n):
            if(a[i][j] != flag):
                w1, b1 = fun(a, x, y, n // 2)
                w2, b2 = fun(a, n // 2 + x, y, n // 2) 
                w3, b3 = fun(a, x, n // 2 + y, n // 2)
                w4, b4 = fun(a, n // 2 + x, n // 2 + y, n // 2)
                return w1 + w2 + w3 + w4, b1 + b2 + b3 + b4
    if (flag == 1):
        return 0, 1
    else:
        return 1, 0

n = int(input())
a = [list(map(int, input().split())) for _ in range(n)]

w, b =fun(a, 0, 0, n)

print(f"{w}\n{b}")