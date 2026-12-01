import sys
import heapq

input = sys.stdin.readline

cites = int(input())
buses = int(input())

graph = [[] for _ in range(cites + 1)]

for _ in range(buses):
    start, end, cost = map(int, input().split())
    graph[start].append((end, cost))

start, end = map(int, input().split())

#다익스트라 진행

INF = float('inf')
dist = [INF] * (cites + 1)
dist[start] = 0

h = []
heapq.heappush(h, (0, start))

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

print(dist[end])