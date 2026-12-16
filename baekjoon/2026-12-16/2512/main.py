# 2512 예산 - https://www.acmicpc.net/problem/2512
# 출처: 문제집 26020
import sys

input = sys.stdin.readline

n = int(input())
req = list(map(int, input().split()))
m = int(input())


hi = max(req)
lo = min(m // n, hi)
answer = 0

while lo <= hi:
    mid = (lo + hi) // 2
    total = sum(min(r, mid) for r in req)
    if total <= m:
        answer = mid
        lo = mid + 1
    else:
        hi = mid - 1

print(answer)