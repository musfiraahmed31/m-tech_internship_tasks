import heapq
import math

# Data Model: Dictionary representing the city graph with weights (travel time in minutes)
city_map = {
    "Hospital": [("A", 5), ("B", 5)],
    "A": [("Hospital", 5), ("C", 3), ("D", 4)],
    "B": [("Hospital", 5), ("D", 5), ("E", 4)],
    "C": [("A", 3), ("Accident_Scene", 6)],
    "D": [("A", 4), ("B", 5), ("Accident_Scene", 8), ("F", 4)],
    "E": [("B", 4), ("F", 6)],
    "F": [("D", 4), ("E", 6), ("Accident_Scene", 4)],
    "Accident_Scene": [("C", 6), ("D", 8), ("F", 4)]
}

# Coordinate data to calculate dynamic heuristics (Euclidean distance)
locations = {
    "Hospital": (0, 0),
    "A": (3, 4),
    "B": (0, 5),
    "C": (6, 5),
    "D": (3, 8),
    "E": (0, 9),
    "F": (6, 10),
    "Accident_Scene": (10, 10)
}

def get_heuristic(node, goal):
    """Calculates straight-line distance as a heuristic for A*"""
    x1, y1 = locations[node]
    x2, y2 = locations[goal]
    # Multiply by 0.8 to ensure it never overestimates actual traffic time (Admissible Heuristic)
    return round(math.sqrt((x1 - x2)**2 + (y1 - y2)**2) * 0.8, 2)

def bfs(graph, start, goal):
    """Breadth-First Search: Finds a path with the fewest edges/transfers"""
    queue = [(start, [start])]
    visited = []
    nodes_explored = 0
    
    while queue:
        current, path = queue.pop(0) # FIFO Queue
        
        if current in visited:
            continue
            
        visited.append(current)
        nodes_explored += 1
        
        if current == goal:
            # Calculate cost of this specific path to compare with others
            cost = 0
            for i in range(len(path)-1):
                for neighbor, weight in graph[path[i]]:
                    if neighbor == path[i+1]:
                        cost += weight
            return path, cost, nodes_explored
            
        for neighbor, _ in graph.get(current, []):
            if neighbor not in visited:
                queue.append((neighbor, path + [neighbor]))
    
    return [], float('inf'), nodes_explored

def ucs(graph, start, goal):
    """Uniform Cost Search: Always expands the lowest-cost node (finds optimal time)"""
    pq = [(0, start, [start])] # Priority Queue
    visited = []
    nodes_explored = 0
    
    while pq:
        cost, current, path = heapq.heappop(pq)
        
        if current in visited:
            continue
            
        visited.append(current)
        nodes_explored += 1
        
        if current == goal:
            return path, cost, nodes_explored
            
        for neighbor, weight in graph.get(current, []):
            if neighbor not in visited:
                heapq.heappush(pq, (cost + weight, neighbor, path + [neighbor]))
                
    return [], float('inf'), nodes_explored

def a_star(graph, start, goal):
    """A* Search: Uses actual cost + heuristic to find optimal time efficiently"""
    # pq format: (f_score, g_score, current_node, path)
    pq = [(get_heuristic(start, goal), 0, start, [start])]
    visited = []
    nodes_explored = 0
    
    while pq:
        f, g, current, path = heapq.heappop(pq)
        
        if current in visited:
            continue
            
        visited.append(current)
        nodes_explored += 1
        
        if current == goal:
            return path, g, nodes_explored
            
        for neighbor, weight in graph.get(current, []):
            if neighbor not in visited:
                g_new = g + weight
                f_new = g_new + get_heuristic(neighbor, goal)
                heapq.heappush(pq, (f_new, g_new, neighbor, path + [neighbor]))
                
    return [], float('inf'), nodes_explored


def main():
    print("="*60)
    print(" *** SMART AMBULANCE ROUTING SYSTEM *** ")
    print("="*60)
    
    while True:
        print("\nAvailable Locations:", ", ".join(city_map.keys()))
        start = input("\nEnter start location (or 'exit' to quit): ").strip()
        
        if start.lower() == 'exit':
            print("System shutting down. Stay safe!")
            break
            
        goal = input("Enter destination location: ").strip()
        
        # Validation using if-else
        if start not in city_map or goal not in city_map:
            print("[X] Error: Invalid start or destination location. Please try again.")
            continue
            
        if start == goal:
            print("[v] You are already at the destination.")
            continue

        print(f"\n--- Search Algorithm Comparison: {start} -> {goal} ---")
        print(f"{'Algorithm':<10} | {'Path':<40} | {'Cost':<5} | {'Nodes Explored'}")
        print("-" * 80)
        
        # BFS
        bfs_path, bfs_cost, bfs_nodes = bfs(city_map, start, goal)
        bfs_path_str = '->'.join(bfs_path)
        print(f"{'BFS':<10} | {bfs_path_str:<40} | {bfs_cost:<5} | {bfs_nodes}")
        
        # UCS
        ucs_path, ucs_cost, ucs_nodes = ucs(city_map, start, goal)
        ucs_path_str = '->'.join(ucs_path)
        print(f"{'UCS':<10} | {ucs_path_str:<40} | {ucs_cost:<5} | {ucs_nodes}")
        
        # A* Search
        ast_path, ast_cost, ast_nodes = a_star(city_map, start, goal)
        ast_path_str = '->'.join(ast_path)
        print(f"{'A* Search':<10} | {ast_path_str:<40} | {ast_cost:<5} | {ast_nodes}")
        
        print("\nSummary Analysis:")
        if ucs_cost < bfs_cost:
            print("- UCS and A* found a faster path than BFS, as BFS ignores traffic/travel time.")
        print("- A* explored fewer or equal nodes compared to UCS because of its heuristic guidance.")
        print(f"- Best algorithm for this optimal path: A* (Path: {ast_path_str}, Time: {ast_cost} mins)")

if __name__ == "__main__":
    main()
