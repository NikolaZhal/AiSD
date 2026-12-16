n = int(input())
lines = [input().split() for i in range(n)]
flag = True
for i in range(n):
    for j in range(n):
        if (lines[i][j] != lines[j][i]) or (lines[i][j] == "1" and i == j):
            flag = False
            break
    if not flag:
        break
print("YES" if flag else "NO")
