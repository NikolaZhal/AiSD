import sys
from collections import deque

input = sys.stdin.readline


def dijkstra_queue(graph, start, n):
    INF = 2009000999
    dist = [INF] * n
    dist[start] = 0

    q = deque([start])

    while q:
        u = q.popleft()

        for v, w in graph[u]:
            new_dist = dist[u] + w

            if new_dist < dist[v]:
                dist[v] = new_dist
                q.append(v)

    return dist


def solve():
    num = int(input())

    for _ in range(num):
        n, m = map(int, input().split())

        graph_dict = [{} for _ in range(n)]

        for _ in range(m):
            u, v, w = map(int, input().split())

            if u == v:
                continue

            if v not in graph_dict[u] or w < graph_dict[u][v]:
                graph_dict[u][v] = w
            if u not in graph_dict[v] or w < graph_dict[v][u]:
                graph_dict[v][u] = w

        graph = [[] for _ in range(n)]
        for u in range(n):
            for v, w in graph_dict[u].items():
                graph[u].append((v, w))

        start = int(input())

        dist = dijkstra_queue(graph, start, n)

        print(*dist)


if __name__ == "__main__":
    solve()
