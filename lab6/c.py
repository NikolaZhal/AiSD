def check_complete_graph(n, edges):
    edge_set = set()
    for i, j in edges:
        edge_set.add((min(i, j), max(i, j)))

    required_edges = n * (n - 1) // 2

    if len(edge_set) == required_edges:
        print("YES")
    else:
        print("NO")


n, m = map(int, input().split())
edges = []
for i in range(m):
    u, v = map(int, input().split())
    edges.append((u, v))

check_complete_graph(n, edges)
