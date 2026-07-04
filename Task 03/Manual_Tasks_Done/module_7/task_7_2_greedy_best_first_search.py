def greedy_bfs(graph, start, goal, heuristic):
    open_list = [start]
    visited = []
    path = []

    while open_list:
        current = min(open_list, key=lambda n: heuristic[n])
        open_list.remove(current)
        path.append(current)

        if current == goal:
            return path

        visited.append(current)
        for neighbor in graph.get(current, []):
            if neighbor not in visited and neighbor not in open_list:
                open_list.append(neighbor)
    return path

graph = {"A": ["B","C"], "B": ["D","E"], "C": ["F"],
         "D": [], "E": ["G"], "F": [], "G": []}

heuristic_1 = {"A":7, "B":6, "C":2, "D":1, "E":1, "F":3, "G":0}
print("Path with Heuristic 1:", greedy_bfs(graph, "A", "G", heuristic_1))

heuristic_2 = {"A":7, "B":2, "C":6, "D":1, "E":1, "F":3, "G":0}
print("Path with Heuristic 2:", greedy_bfs(graph, "A", "G", heuristic_2))
