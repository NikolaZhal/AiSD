import heapq


def dijkstra(graph, start, end, n):
    dist = [float("inf")] * (n + 1)
    dist[start] = 0

    pq = [(0, start)]

    while pq:
        cur_dist, cur_vertex = heapq.heappop(pq)

        if cur_vertex == end:
            return dist[end]

        if cur_dist > dist[cur_vertex]:
            continue

        for neighbor, weight in graph[cur_vertex]:
            new_dist = cur_dist + weight
            if new_dist < dist[neighbor]:
                dist[neighbor] = new_dist
                heapq.heappush(pq, (new_dist, neighbor))

    return -1


n = int(input())
price = [0] + list(map(int, input().split()))

m = int(input())

graph = [[] for _ in range(n + 1)]

for _ in range(m):
    u, v = map(int, input().split())
    graph[u].append((v, price[u]))
    graph[v].append((u, price[v]))

print(dijkstra(graph, 1, n, n))
