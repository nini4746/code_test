import sys
import heapq

input = sys.stdin.readline

h = []

n = int(input())

for x in range(n):
    val = int(input())
    if (val == 0 and h):
        print(heapq.heappop(h))
    elif (val == 0 and not h):
        print("0")
    else :
        heapq.heappush(h, val)