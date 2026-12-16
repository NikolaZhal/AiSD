def check_topological_sort(n, edges, permutation):
    pos = [0] * (n + 1)
    for index, vertex in enumerate(permutation):
        pos[vertex] = index

    for u, v in edges:
        if pos[u] > pos[v]:
            return "NO"

    return "YES"


n, m = map(int, input().split())

edges = []
for i in range(m):
    u, v = map(int, input().split())
    edges.append((u, v))

permutation = list(map(int, input().split()))

print(check_topological_sort(n, edges, permutation))
