def bfs(graph, start):
    visited = []
    queue = [start]
    
    while queue:
        node = queue.pop(0)
        if node not in visited:
            print(node, end=" ")
            visited.append(node)
            for neighbor in graph.get(node, []):
                if neighbor not in visited:
                    queue.append(neighbor)
    print()

graph = {
    "1": ["2", "3", "4"],
    "2": ["5", "6"],
    "3": ["7"],
    "4": ["8"],
    "5": [],
    "6": ["8"],
    "7": [],
    "8": []
}
print("BFS Traversal:")
bfs(graph, "1")
