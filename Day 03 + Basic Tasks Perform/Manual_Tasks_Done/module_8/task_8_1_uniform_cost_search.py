import heapq

def ucs_with_updates(graph, start, goal):
    pq = [(0, start, [])]
    visited = []
    
    print(f"Initial Priority Queue: {pq}")

    while pq:
        cost, node, path = heapq.heappop(pq)
        print(f"\nPopped node '{node}' with cost {cost}")
        
        if node in visited:
            continue
        visited.append(node)
        path = path + [node]

        if node == goal:
            return cost, path

        for neighbor, edge_cost in graph.get(node, []):
            if neighbor not in visited:
                heapq.heappush(pq, (cost + edge_cost, neighbor, path))
        print(f"Priority Queue after expanding {node}: {pq}")
        
    return float("inf"), []

graph_10_nodes = {
    "A": [("B",2),("C",5),("D",1)],
    "B": [("E",3),("F",1)],
    "C": [("F",2),("G",4)],
    "D": [("C",3),("H",6)],
    "E": [("I",7)],
    "F": [("I",3),("J",8)],
    "G": [("J",2)],
    "H": [("J",5)],
    "I": [("J",1)],
    "J": []
}

cost, path = ucs_with_updates(graph_10_nodes, "A", "J")
print(f"\nFinal Path: {path}, Cost: {cost}")
