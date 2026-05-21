import heapq

roads = {
    'Edinburgh': [('Glasgow', 70), ('Stirling', 50), ('Perth', 100)],
    'Glasgow': [('Edinburgh', 70), ('Stirling', 50)],
    'Stirling': [('Glasgow', 50), ('Edinburgh', 70), ('Perth', 40)],
    'Perth': [('Stirling', 40), ('Edinburgh', 100), ('Dundee', 60)],
    'Dundee': [('Perth', 60)]
}

def dijkstra(graph, start, end):
    queue = [(0, start, [start])]
    visited = set()
    while queue:
        dist, current_node, path = heapq.heappop(queue)
        if current_node == end:
            return dist, path
        if current_node in visited:
            continue
        visited.add(current_node)

        for neighbor, weight in graph[current_node]:
            if neighbor not in visited:
                heapq.heappush(queue, (dist+weight, neighbor, path+[neighbor]))
    return float('inf'), []

distance, path = dijkstra(roads, 'Edinburgh', 'Dundee')
print(distance)
print(f"path: {' --> '.join(path)}")



