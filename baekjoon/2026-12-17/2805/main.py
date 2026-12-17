# 2805 나무 자르기 - https://www.acmicpc.net/problem/2805
# 출처: 추천: 나중에
import sys

input = sys.stdin.readline

n, m = map(int, input().split())

trees = list(map(int, input().split()))

lo = 0
hi = max(trees)

answer = 0

while lo <= hi:
    h = (lo + hi) // 2
    result = sum(t - h for t in trees if t > h)

    if result >= m:
        lo = h + 1
        answer = h

    elif result < m:
        hi = h - 1 

print(answer)

