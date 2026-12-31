graph = {
    'A': [('B', 1), ('C', 3)],
    'B': [('D', 2)],
    'C': [('D', 1)],
    'D': []
}

h = {'A': 3, 'B': 2, 'C': 1, 'D': 0}

def astar(start, goal):
    open_list = [(h[start], 0, start, [start])]

    while open_list:
        open_list.sort()
        f, cost, node, path = open_list.pop(0)

        if node == goal:
            print("Path:", path)
            print("Cost:", cost)
            return

        for nxt, w in graph[node]:
            g = cost + w
            open_list.append((g + h[nxt], g, nxt, path + [nxt]))

astar('A', 'D')
