def dfs_all_paths(graph, start, end, path=None):
    if path is None:
        path = []
    path = path + [start]
    if start == end:
        return [path]
    if start not in graph:
        return []
    paths = []
    for node in graph[start]:
        if node not in path:
            newpaths = dfs_all_paths(graph, node, end, path)
            for newpath in newpaths:
                paths.append(newpath)
    return paths

graph = {
    "A": ["B", "C", "D"],
    "B": ["E", "F"],
    "C": ["F"],
    "D": ["G", "F"],
    "E": [],
    "F": [],
    "G": []
}

paths = dfs_all_paths(graph, "A", "F")
print("All paths from A to F:")
for p in paths:
    print(p)
