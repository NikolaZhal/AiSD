def find_sources_and_sinks(matrix):
    n = len(matrix)
    sources = []
    sinks = []

    for i in range(n):
        is_source = True
        is_sink = True

        for j in range(n):
            if matrix[j][i] == 1:
                is_source = False
            if matrix[i][j] == 1:
                is_sink = False

        if is_source:
            sources.append(i + 1)
        if is_sink:
            sinks.append(i + 1)

    print(len(sources))
    for i in sources:
        print(i)

    print(len(sinks))
    for i in sinks:
        print(i)


n = int(input())
matrix = []
for i in range(n):
    row = list(map(int, input().split()))
    matrix.append(row)

find_sources_and_sinks(matrix)
