# 14503 로봇 청소기 - https://www.acmicpc.net/problem/14503
# 출처: 추천: 그리디/구현

import sys

input = sys.stdin.readline

n, m = map(int, input().split())

i, j, d = map(int, input().split())

board = [list(map(int, input().split())) for _ in range(n)]

dxy = [(-1, 0), (0, 1), (1, 0), (0, -1)]

answer = 0

while True:

    if board[i][j] == 0:
        board[i][j] = 2
        answer += 1

    elif any(board[i + dx][j + dy] == 0 for dx, dy in dxy):
        d = (d - 1) % 4
        if board[i + dxy[d][0]][j + dxy[d][1]]  == 0:
            i = i + dxy[d][0]
            j = j + dxy[d][1]
        continue
    else : 
        if board[i + dxy[(d - 2) % 4][0]][j + dxy[(d - 2) % 4][1]] != 1:
            i = i + dxy[(d - 2) % 4][0]
            j = j + dxy[(d - 2) % 4][1]
            continue
        break

print(answer)
