import sys

input = sys.stdin.readline

class matrix:
    def __init__(self, arr, n):
        self.arr = arr
        self.n = n

    def __mul__(self, other):
        res = [[0] * self.n for _ in range(self.n)]
        for i in range(self.n):
            for j in range(self.n):
                s = 0
                for k in range(self.n):
                    s += self.arr[i][k] * other.arr[k][j]
                res[i][j] = s
        return matrix(res, self.n)

    def __mod__(self, k):
        res = [[x % k for x in row] for row in self.arr]
        return matrix(res, self.n)


def fun(m, b):

    if (b == 1):
        return m % 1000 #
    else:
        if (b % 2 == 0):
            n = fun(m, b // 2)
            n = n * n % 1000 #
        else:
            n = (fun(m, b - 1) * m % 1000) % 1000 #
    return n



n, b = map(int, input().split())
arr = [list(map(int, input().split())) for _ in range(n)]

m = matrix(arr, n)
result = fun(m, b)

for row in result.arr:
    print(*row)

'''
재귀 함수가 중요하다 <<

b가 짝수 = (a^(b/2))^2
b가 홀수 = a^(b-1) * a^1

5 + 1
2 2 + 1 
1 1 1 1 + 1
'''

