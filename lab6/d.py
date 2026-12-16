def count_connected_vertices(matrix, start, n):
    visited = [False] * n

    def dfs(v):
        visited[v] = True
        for u in range(n):
            if matrix[v][u] == 1 and not visited[u]:
                dfs(u)

    dfs(start)

    count = 0
    for v in range(n):
        if visited[v]:
            count += 1

    return count


n, s = map(int, input().split())
matrix = []
for i in range(n):
    row = list(map(int, input().split()))
    matrix.append(row)

result = count_connected_vertices(matrix, s - 1, n)
print(result)
