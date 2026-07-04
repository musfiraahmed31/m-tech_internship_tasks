import heapq

def a_star(graph, start, goal, heuristic):
    open_list = []
    visited = set()
    heapq.heappush(open_list, (heuristic[start], 0, start, [start]))

    while open_list:
        f, g, current, path = heapq.heappop(open_list)
        if current == goal:
            return path, g
        if current in visited:
            continue
        visited.add(current)

        for neighbor, cost in graph.get(current, {}).items():
            if neighbor not in visited:
                heapq.heappush(open_list, (g + cost + heuristic[neighbor], g + cost, neighbor, path + [neighbor]))
    return None, float("inf")

city_graph = {
    "Warehouse": {"StoreA": 10, "StoreB": 15, "StoreC": 20},
    "StoreA": {"StoreD": 12, "StoreE": 5},
    "StoreB": {"StoreE": 8, "StoreF": 10},
    "StoreC": {"StoreF": 15},
    "StoreD": {"Destination": 8},
    "StoreE": {"StoreD": 4, "Destination": 10},
    "StoreF": {"Destination": 6},
    "Destination": {}
}

heuristic = {
    "Warehouse": 25,
    "StoreA": 15,
    "StoreB": 12,
    "StoreC": 18,
    "StoreD": 7,
    "StoreE": 9,
    "StoreF": 5,
    "Destination": 0
}

path, cost = a_star(city_graph, "Warehouse", "Destination", heuristic)
print(f"Optimal Route: {' -> '.join(path)}, Total Distance: {cost}")
