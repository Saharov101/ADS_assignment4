from collections import deque

graph = {
    'A': ['C', 'B', 'D'],
    'B': ['A', 'C', 'E', 'G'],
    'C': ['A', 'B', 'D'],
    'D': ['C', 'A'],
    'E': ['G', 'F', 'B'],
    'F': ['G', 'E'],
    'G': ['F', 'B']
}

def DFS(graph, node, visited=None, path=None):
    if visited is None:
        visited = set()
        path = []

    visited.add(node)
    path.append(node)

    for neighbor in graph[node]:
        if neighbor not in visited:
            DFS(graph, neighbor, visited, path)
    return path

def BFS(graph, start):
    visited = {start}
    queue = deque([start])
    path = []

    while queue:
        node = queue.popleft()
        path.append(node)
        for neighbor in graph[node]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)
    return path

print("DFS Trace:", " --> ".join(DFS(graph, 'A')))
print("BFS Trace:", " --> ".join(BFS(graph, 'A')))