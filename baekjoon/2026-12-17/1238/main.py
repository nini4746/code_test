# 1238 파티 - https://www.acmicpc.net/problem/1238
# 출처: 추천: 최단 경로
import sys
import heapq

input = sys.stdin.readline

people, road, target = map(int, input().split())

graph = [[] for _ in range(people + 1)]
reverse = [[] for _ in range(people + 1)]
for _ in range(road):
    start, end, cost = map(int, input().split())
    graph[start].append((end, cost))
    reverse[end].append((start, cost))

def dijkstra(start, g):
    INF = float('inf')
    dist = [INF] * (road + 1)
    dist[start] = 0

    h = []
    heapq.heappush(h, (0, start))

    while h:
        d, now = heapq.heappop(h)

        if dist[now] < d:
            continue

        else:
            for nxt, cost in g[now]:
                new_d = d + cost
                if new_d < dist[nxt]:
                    dist[nxt] = new_d
                    heapq.heappush(h, (new_d, nxt))
    return dist

back = dijkstra(target, graph)
go = dijkstra(target, reverse)

print(max(go[i] + back[i] for i in range(1, people + 1)))




