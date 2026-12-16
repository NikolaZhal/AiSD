from collections import deque


def knight_shortest_path(n, x1, y1, x2, y2):
    moves = [(1, 2), (1, -2), (-1, 2), (-1, -2), (2, 1), (2, -1), (-2, 1), (-2, -1)]

    if (x1, y1) == (x2, y2):
        return 0, [(x1, y1)]

    visited = {(x1, y1): True}
    parent = {(x1, y1): None}
    queue = deque([(x1, y1)])

    found = False
    while queue:
        x, y = queue.popleft()

        if (x, y) == (x2, y2):
            found = True
            break

        for dx, dy in moves:
            nx, ny = x + dx, y + dy
            if 1 <= nx <= n and 1 <= ny <= n:
                if (nx, ny) not in visited:
                    visited[(nx, ny)] = True
                    parent[(nx, ny)] = (x, y)
                    queue.append((nx, ny))

    if not found:
        return -1, []

    path = []
    curr = (x2, y2)
    while curr is not None:
        path.append(curr)
        curr = parent[curr]

    path.reverse()
    return len(path) - 1, path


n = int(input())
x1, y1 = map(int, input().split())
x2, y2 = map(int, input().split())

k, path = knight_shortest_path(n, x1, y1, x2, y2)

print(k)
for x, y in path:
    print(x, y)
