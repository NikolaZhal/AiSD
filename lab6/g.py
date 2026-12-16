from collections import deque


def is_connected(n, edges):
    graph = {i: [] for i in range(1, n + 1)}
    for u, v in edges:
        graph[u].append(v)
        graph[v].append(u)

    visited = [False] * (n + 1)
    queue = deque([1])
    visited[1] = True
    count = 1

    while queue:
        v = queue.popleft()
        for neighbor in graph[v]:
            if not visited[neighbor]:
                visited[neighbor] = True
                queue.append(neighbor)
                count += 1

    return count == n


n, m = map(int, input().split())

edges = []
for i in range(m):
    u, v = map(int, input().split())
    edges.append((u, v))

if m == n - 1 and is_connected(n, edges):
    print("YES")
else:
    print("NO")
