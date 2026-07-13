import heapq

# 1. Data Model
city_graph = {
    "A": {"B": 4, "C": 2},
    "B": {"A": 4, "D": 5, "E": 12},
    "C": {"A": 2, "D": 8, "F": 10},
    "D": {"B": 5, "C": 8, "E": 2, "G": 6},
    "E": {"B": 12, "D": 2, "H": 3},
    "F": {"C": 10, "G": 3, "I": 6},
    "G": {"D": 6, "F": 3, "H": 4, "J": 4},
    "H": {"E": 3, "G": 4, "J": 5},
    "I": {"F": 6, "J": 2},
    "J": {"G": 4, "H": 5, "I": 2}
}

heuristic = {
    "A": 10, "B": 8, "C": 9, "D": 7,
    "E": 5, "F": 6, "G": 4, "H": 2,
    "I": 2, "J": 0
}

# 2. Functions
def bfs(graph, start, goal):
    queue = [(start, [start], 0)]
    visited = []
    nodes_explored = 0
    while queue:
        node, path, cost = queue.pop(0)
        nodes_explored += 1
        if node == goal:
            return path, "N/A", nodes_explored
        if node not in visited:
            visited.append(node)
            for neighbor, edge_cost in graph.get(node, {}).items():
                if neighbor not in visited:
                    queue.append((neighbor, path + [neighbor], cost + edge_cost))
    return [], "N/A", nodes_explored

def ucs(graph, start, goal):
    pq = [(0, start, [start])]
    visited = set()
    nodes_explored = 0
    while pq:
        cost, node, path = heapq.heappop(pq)
        nodes_explored += 1
        if node == goal:
            return path, cost, nodes_explored
        if node in visited:
            continue
        visited.add(node)
        for neighbor, edge_cost in graph.get(node, {}).items():
            if neighbor not in visited:
                heapq.heappush(pq, (cost + edge_cost, neighbor, path + [neighbor]))
    return [], float("inf"), nodes_explored

def a_star(graph, start, goal, heur):
    pq = [(heur.get(start, 0), 0, start, [start])]
    visited = set()
    nodes_explored = 0
    while pq:
        f, g, node, path = heapq.heappop(pq)
        nodes_explored += 1
        if node == goal:
            return path, g, nodes_explored
        if node in visited:
            continue
        visited.add(node)
        for neighbor, edge_cost in graph.get(node, {}).items():
            if neighbor not in visited:
                heapq.heappush(pq, (g + edge_cost + heur.get(neighbor, 0), g + edge_cost, neighbor, path + [neighbor]))
    return [], float("inf"), nodes_explored

# 5. User Interaction
if __name__ == "__main__":
    print("Nodes available:", ", ".join(city_graph.keys()))
    start_node = input("Enter start node: ").strip().upper()
    goal_node = input("Enter goal node: ").strip().upper()

    if start_node not in city_graph or goal_node not in city_graph:
        print("Invalid nodes entered.")
    else:
        # 3. Comparison
        results = [
            ("BFS", *bfs(city_graph, start_node, goal_node)),
            ("UCS", *ucs(city_graph, start_node, goal_node)),
            ("A*", *a_star(city_graph, start_node, goal_node, heuristic))
        ]

        # 4. Analysis
        print("\n--- Search Algorithm Comparison ---")
        print(f"{'Algorithm':<12} | {'Path':<20} | {'Cost':<5} | {'Nodes Explored'}")
        print("-" * 13 + "|" + "-" * 22 + "|" + "-" * 7 + "|" + "-" * 15)
        
        best_algo = ""
        min_cost = float("inf")
        
        for algo, path, cost, nodes in results:
            path_str = "->".join(path)
            cost_str = str(cost)
            print(f"{algo:<12} | {path_str:<20} | {cost_str:<5} | {nodes}")
            
            if cost != "N/A" and cost < min_cost:
                min_cost = cost
                best_algo = algo

        print(f"\nBest algorithm for shortest path: {best_algo}")
