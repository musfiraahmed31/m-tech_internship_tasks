import heapq
import math
from data import locations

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
