import sys
from itertools import combinations
from collections import deque

input = sys.stdin.readline

n , m = map(int, input().split())


board = [list(map(int, input().split())) for _ in range(n)]

empty = []
virus = []

for i in range(n):
    for j in range(m):
        if board[i][j] == 0:
            empty.append((i, j))
        elif board[i][j] == 2:
            virus.append((i, j))
        
dx = [1, -1, 0, 0]
dy = [0, 0, 1, -1]

answer = 0

for walls in combinations(empty, 3):
    new_board = [row[:] for row in board]
    for x, y in walls:
        new_board[x][y] = 1
    q = deque(virus)
    while q:
        x, y = q.popleft()
        for d in range(4):
            nx = x + dx[d]
            ny = y + dy[d]

            if 0 <= nx < n and 0 <= ny < m and new_board[nx][ny] == 0:
                new_board[nx][ny] = 2
                q.append((nx, ny))

    safe = sum(row.count(0) for row in new_board)
    answer = max(answer, safe)

print(answer)