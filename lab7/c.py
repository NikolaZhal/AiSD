import heapq


def dijkstra(graph, start, end, n):
    dist = [float("inf")] * (n + 1)
    prev = [-1] * (n + 1)
    dist[start] = 0

    pq = [(0, start)]

    while pq:
        cur_dist, cur_vertex = heapq.heappop(pq)

        if cur_vertex == end:
            break

        if cur_dist > dist[cur_vertex]:
            continue

        for neighbor in range(1, n + 1):
            weight = graph[cur_vertex][neighbor]
            if weight != -1:
                new_dist = cur_dist + weight
                if new_dist < dist[neighbor]:
                    dist[neighbor] = new_dist
                    prev[neighbor] = cur_vertex
                    heapq.heappush(pq, (new_dist, neighbor))

    if dist[end] == float("inf"):
        return [-1]

    path = []
    curr = end
    while curr != -1:
        path.append(curr)
        curr = prev[curr]

    return path[::-1]


n, s, f = map(int, input().split())

graph = [[-1] * (n + 1) for _ in range(n + 1)]
for i in range(1, n + 1):
    row = list(map(int, input().split()))
    for j in range(n):
        graph[i][j + 1] = row[j]

path = dijkstra(graph, s, f, n)
if path == [-1]:
    print(-1)
else:
    print(*path)
