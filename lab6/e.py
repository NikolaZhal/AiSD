from collections import deque


def find_connected_components(n, edges):
    graph = {i: [] for i in range(1, n + 1)}
    for u, v in edges:
        graph[u].append(v)
        graph[v].append(u)

    visited = [False] * (n + 1)
    components = []

    for start in range(1, n + 1):
        if not visited[start]:
            component = []
            queue = deque([start])
            visited[start] = True

            while queue:
                v = queue.popleft()
                component.append(v)

                for neighbor in graph[v]:
                    if not visited[neighbor]:
                        visited[neighbor] = True
                        queue.append(neighbor)

            components.append(component)

    return components


n, m = map(int, input().split())

edges = []
for i in range(m):
    u, v = map(int, input().split())
    edges.append((u, v))

components = find_connected_components(n, edges)

print(len(components))
for component in components:
    print(len(component))
    print(" ".join(map(str, component)))
