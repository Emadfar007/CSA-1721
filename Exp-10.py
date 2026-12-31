colors = ['Red', 'Green', 'Blue']

graph = {
    'A': ['B', 'C'],
    'B': ['A', 'C'],
    'C': ['A', 'B']
}

result = {}

def solve(node):
    if node not in graph:
        return True

    for color in colors:
        if all(result.get(n) != color for n in graph[node]):
            result[node] = color

            if len(result) == len(graph):
                return True

            remaining = [n for n in graph if n not in result]
            if solve(remaining[0]):
                return True

            del result[node]

    return False

solve('A')
print("Map Coloring:", result)
