from itertools import permutations

graph = [
    [0, 10, 15, 20],
    [10, 0, 35, 25],
    [15, 35, 0, 30],
    [20, 25, 30, 0]
]

n = len(graph)
best = float('inf')

for p in permutations(range(1, n)):
    path = (0,) + p + (0,)
    cost = sum(graph[path[i]][path[i+1]] for i in range(n))

    if cost < best:
        best = cost
        route = path

print("Shortest Path:", route)
print("Minimum Cost:", best)
