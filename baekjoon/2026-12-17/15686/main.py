# 15686 치킨 배달 - https://www.acmicpc.net/problem/15686
# 출처: 문제집 26020
import sys
from itertools import combinations

input = sys.stdin.readline

n, m = map(int, input().split())

board = [list(map(int, input().split())) for _ in range(n)]

chick = []
house = []

for i in range(n):
    for j in range(n):
        if board[i][j] == 2:
            chick.append((i, j))
        if board[i][j] == 1:
            house.append((i, j))

answer = float('inf')

for c in combinations(chick, m):
    tmp = 0
    for i, j in house:
        dist = float('inf')
        for x, y in c:
            if abs(i - x) + abs(j - y) < dist:
                dist = abs(i - x) + abs(j - y)
        tmp += dist
    if tmp < answer:
        answer = tmp

print(answer)
'''

조합 필요
그냥 무식하게 다 한다음 결론은? 뭐가 제일 좋다~~ 이런식으로 끝나는 문제같음



'''