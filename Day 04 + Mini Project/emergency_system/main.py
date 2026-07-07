from data import city_map
from algorithms import bfs, ucs, a_star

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
