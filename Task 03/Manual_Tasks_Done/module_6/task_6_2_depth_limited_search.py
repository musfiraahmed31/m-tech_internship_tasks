def dls(graph, node, goal, limit, depth=0, visited=None):
    if visited is None:
        visited = []
    visited.append(node)
    print(f"Visiting: {node}, Depth: {depth}")

    if node == goal:
        return True
    if depth >= limit:
        return False

    for neighbor in graph.get(node, []):
        if neighbor not in visited:
            if dls(graph, neighbor, goal, limit, depth + 1, visited.copy()):
                return True
    return False

graph = {
    "A": ["B", "C", "D"],
    "B": ["E", "F"],
    "C": ["F"],
    "D": ["G", "F"],
    "E": [],
    "F": [],
    "G": []
}

print("DLS with limit 2 (Goal F):")
res = dls(graph, "A", "F", 2)
print("Found?", res)

print("\nDLS with limit 4 (Goal F):")
res2 = dls(graph, "A", "F", 4)
print("Found?", res2)
