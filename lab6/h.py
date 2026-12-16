from collections import deque


def find_shortest_path(n, matrix, start, end):
    if start == end:
        return 0, []

    visited = [False] * n
    parent = [-1] * n

    queue = deque([start])
    visited[start] = True

    while queue:
        current = queue.popleft()

        if current == end:
            break

        for neighbor in range(n):
            if matrix[current][neighbor] == 1 and not visited[neighbor]:
                visited[neighbor] = True
                parent[neighbor] = current
                queue.append(neighbor)

    if not visited[end]:
        return -1, []

    path = []
    curr = end
    while curr != -1:
        path.append(curr + 1)
        curr = parent[curr]
    path.reverse()
    return len(path) - 1, path


n = int(input())
matrix = []
for _ in range(n):
    row = list(map(int, input().split()))
    matrix.append(row)

start, end = map(int, input().split())

start_idx = start - 1
end_idx = end - 1

length, path = find_shortest_path(n, matrix, start_idx, end_idx)

if length == -1:
    print(-1)
elif length == 0:
    print(0)
else:
    print(length)
    print(" ".join(map(str, path)))
