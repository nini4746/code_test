import sys

input = sys.stdin.readline

n = int(input())


meetings = []

for _ in range(n):
    start, end = map(int, input().split())
    meetings.append((start, end))

meetings.sort(key=lambda x: (x[1], x[0]))

e = 0
cnt = 0

for x in range(n):
    if e <= meetings[x][0]:
        cnt += 1
        e = meetings[x][1]

print(cnt)
