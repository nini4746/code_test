# 1753 최단경로 - https://www.acmicpc.net/problem/1753
# 출처: 추천: 최단 경로
import sys
import heapq

input = sys.stdin.readline

v, e = map(int, input().split())

k = int(input())

graph = [[] for _ in range (v + 1)]

for _ in range(e):
    start, end, cost = map(int, input().split())
    graph[start].append((end, cost))

INF = float('inf')
dist = [INF] * (v + 1)
dist[k] = 0

h = []
heapq.heappush(h, (0, k))

while h:
    d, now = heapq.heappop(h)

    if dist[now] < d:
        continue

    else:
        for nxt, cost in graph[now]:
            new_d = d + cost
            if new_d < dist[nxt]:
                dist[nxt] = new_d
                heapq.heappush(h, (new_d, nxt))

for i in range(1, v + 1):
    if dist[i] == INF:
        print("INF")
    else:
        print(dist[i])