def bfs_path_exists(graph, start, end):
    visited = []
    queue = [start]
    
    while queue:
        node = queue.pop(0)
        if node == end:
            return True
        if node not in visited:
            visited.append(node)
            for neighbor in graph.get(node, []):
                if neighbor not in visited:
                    queue.append(neighbor)
    return False

graph = {
    "A": ["B", "C"],
    "B": ["D", "E"],
    "C": ["F"],
    "D": [],
    "E": ["F"],
    "F": []
}
print("Path A to F exists?", bfs_path_exists(graph, "A", "F"))
print("Path D to C exists?", bfs_path_exists(graph, "D", "C"))
