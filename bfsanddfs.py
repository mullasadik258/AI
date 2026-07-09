from collections import deque

# ---------------- BFS ----------------
def bfs(graph, start):
    visited = set()
    queue = deque([start])

    visited.add(start)
    order = []

    while queue:
        vertex = queue.popleft()
        order.append(vertex)

        for neighbor in graph[vertex]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)

    return order


# ---------------- DFS ----------------
def dfs(graph, start, visited=None, order=None):
    if visited is None:
        visited = set()

    if order is None:
        order = []

    visited.add(start)
    order.append(start)

    for neighbor in graph[start]:
        if neighbor not in visited:
            dfs(graph, neighbor, visited, order)

    return order


# ---------------- Main Program ----------------
if __name__ == "__main__":
    graph = {
        'A': ['B', 'C'],
        'B': ['D', 'E'],
        'C': ['F'],
        'D': [],
        'E': ['F'],
        'F': []
    }

    start = 'A'

    print("Graph:")
    for node in graph:
        print(f"{node} -> {graph[node]}")

    print("\nBFS Traversal:")
    print(bfs(graph, start))

    print("\nDFS Traversal:")
    print(dfs(graph, start))