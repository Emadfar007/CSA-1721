from collections import deque

def safe(m, c):
    return (m == 0 or m >= c) and (3-m == 0 or 3-m >= 3-c)

def solve():
    q = deque([((3, 3, 1), [])])
    visited = set()

    while q:
        state, path = q.popleft()
        m, c, b = state

        if state == (0, 0, 0):
            print(path + [state])
            return

        if state in visited:
            continue
        visited.add(state)

        for x, y in [(1,0), (2,0), (0,1), (0,2), (1,1)]:
            nm = m - x if b else m + x
            nc = c - y if b else c + y
            ns = (nm, nc, 1-b)

            if 0 <= nm <= 3 and 0 <= nc <= 3 and safe(nm, nc):
                q.append((ns, path + [state]))

solve()
