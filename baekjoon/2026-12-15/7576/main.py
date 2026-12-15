# 7576 토마토 - https://www.acmicpc.net/problem/7576
# 출처: 추천: 나중에
import sys
from collections import deque

input = sys.stdin.readline

m, n = map(int, input().split())

board = [list(map(int, input().split())) for _ in range(n)]

ripe = []

for i in range(n):
    for j in range(m):
        if board[i][j] == 1:
            ripe.append((i, j))

dx = [1, -1, 0, 0]
dy = [0, 0, 1, -1]

answer = 0

q = deque(ripe)

while q:
    today = q
    q = deque()
    for x, y in today:
        for d in range(4):
            nx = x + dx[d]
            ny = y + dy[d]
            if 0 <= nx < n and 0 <= ny < m and board[nx][ny] == 0:
                board[nx][ny] = 1
                q.append((nx, ny))
    answer += 1

for i in range(n):
    for j in range(m):
        if board[i][j] == 0:
            print(-1)
            exit()

print(answer - 1)
        