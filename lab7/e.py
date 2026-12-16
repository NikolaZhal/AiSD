import heapq

n = int(input())
d, v = map(int, input().split())
r = int(input())

buses = [[] for _ in range(n + 1)]
for _ in range(r):
    a, t1, b, t2 = map(int, input().split())
    buses[a].append((t1, t2, b))

dist = [float("inf")] * (n + 1)
dist[d] = 0
pq = [(0, d)]

while pq:
    cur_time, cur_v = heapq.heappop(pq)

    if cur_time > dist[cur_v]:
        continue

    if cur_v == v:
        break

    for dep, arr, to in buses[cur_v]:
        if dep >= cur_time and arr < dist[to]:
            dist[to] = arr
            heapq.heappush(pq, (arr, to))

print(dist[v] if dist[v] != float("inf") else -1)
