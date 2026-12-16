INF = float("inf")

n, m = map(int, input().split())

dist = [[INF] * n for _ in range(n)]
for i in range(n):
    dist[i][i] = 0

for _ in range(m):
    s, e, l = map(int, input().split())
    s -= 1
    e -= 1
    dist[s][e] = l
    dist[e][s] = l

for k in range(n):
    for i in range(n):
        for j in range(n):
            if dist[i][k] + dist[k][j] < dist[i][j]:
                dist[i][j] = dist[i][k] + dist[k][j]

best_vertex = 0
best_ecc = max(dist[0])

for i in range(1, n):
    ecc = max(dist[i])
    if ecc < best_ecc:
        best_ecc = ecc
        best_vertex = i

print(best_vertex + 1)
