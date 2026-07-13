def dls(graph, node, goal, limit):
    if node == goal: return True
    if limit <= 0: return False
    for neighbor in graph.get(node, []):
        if dls(graph, neighbor, goal, limit - 1):
            return True
    return False

def ids_with_counts(graph, start, goal):
    depth = 0
    total_iterations = 0
    while True:
        print(f"Searching at depth: {depth}")
        total_iterations += 1
        if dls(graph, start, goal, depth):
            print(f"Goal found at depth {depth}")
            print(f"Total iterations (depth loops): {total_iterations}")
            break
        depth += 1
        if depth > 20: # fail safe
            break

graph = {"A": ["B","C"], "B": ["D","E"], "C": ["F"],
         "D": [], "E": ["G"], "F": [], "G": []}
ids_with_counts(graph, "A", "G")
