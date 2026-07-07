import tkinter as tk
from tkinter import ttk
import tkinter.font as tkfont
from data import city_map
from algorithms import bfs, ucs, a_star

def run_algorithms():
    start = start_var.get()
    goal = goal_var.get()
    
    # Clear output screen
    output_text.config(state=tk.NORMAL)
    output_text.delete(1.0, tk.END)
    
    if start not in city_map or goal not in city_map:
        output_text.insert(tk.END, "❌ ERROR: Invalid start or destination location.\n", "error")
        output_text.config(state=tk.DISABLED)
        return
        
    if start == goal:
        output_text.insert(tk.END, "✅ SUCCESS: You are already at the destination.\n", "success")
        output_text.config(state=tk.DISABLED)
        return
        
    output_text.insert(tk.END, f"╔════════════════════════════════════════════════════════════════════════════════╗\n", "header")
    output_text.insert(tk.END, f"║  SEARCH ALGORITHM COMPARISON:  {start:<15} ➔  {goal:<18} ║\n", "header")
    output_text.insert(tk.END, f"╠════════════════════════════════════════════════════════════════════════════════╣\n", "header")
    output_text.insert(tk.END, f"║ {'Algorithm':<11} │ {'Path':<41} │ {'Cost':<5} │ {'Nodes Explored'} ║\n", "header")
    output_text.insert(tk.END, f"╟─────────────┼───────────────────────────────────────────┼───────┼────────────────╢\n", "header")
    
    # BFS
    bfs_path, bfs_cost, bfs_nodes = bfs(city_map, start, goal)
    bfs_path_str = ' ➔ '.join(bfs_path)
    output_text.insert(tk.END, f"║ {'BFS':<11} │ {bfs_path_str:<41} │ {bfs_cost:<5} │ {bfs_nodes:<14} ║\n", "normal")
    
    # UCS
    ucs_path, ucs_cost, ucs_nodes = ucs(city_map, start, goal)
    ucs_path_str = ' ➔ '.join(ucs_path)
    output_text.insert(tk.END, f"║ {'UCS':<11} │ {ucs_path_str:<41} │ {ucs_cost:<5} │ {ucs_nodes:<14} ║\n", "normal")
    
    # A* Search
    ast_path, ast_cost, ast_nodes = a_star(city_map, start, goal)
    ast_path_str = ' ➔ '.join(ast_path)
    output_text.insert(tk.END, f"║ {'A* Search':<11} │ {ast_path_str:<41} │ {ast_cost:<5} │ {ast_nodes:<14} ║\n", "highlight")
    
    output_text.insert(tk.END, f"╚════════════════════════════════════════════════════════════════════════════════╝\n\n", "header")
    
    output_text.insert(tk.END, "  📊 SUMMARY ANALYSIS:\n", "bold")
    if ucs_cost < bfs_cost:
        output_text.insert(tk.END, "  • UCS and A* found a faster path than BFS (BFS ignores traffic/travel time).\n", "normal")
    output_text.insert(tk.END, "  • A* explored fewer (or equal) nodes compared to UCS due to its heuristic.\n", "normal")
    output_text.insert(tk.END, f"  • Best optimal algorithm: A* (Path: {ast_path_str} | Time: {ast_cost} mins)\n", "success")
    
    output_text.config(state=tk.DISABLED)

# --- UI Setup & Styling ---
root = tk.Tk()
root.title("🚨 Smart Ambulance Routing System")
root.geometry("880x650")
root.configure(bg="#1E1E2E") # Modern dark theme background

# Custom Fonts
title_font = tkfont.Font(family="Segoe UI", size=24, weight="bold")
label_font = tkfont.Font(family="Segoe UI", size=12, weight="bold")
btn_font = tkfont.Font(family="Segoe UI", size=13, weight="bold")
console_font = tkfont.Font(family="Consolas", size=11)

# Title Banner
title_frame = tk.Frame(root, bg="#f38ba8", pady=15)
title_frame.pack(fill=tk.X)
tk.Label(title_frame, text="🚑 SMART AMBULANCE DISPATCH", font=title_font, bg="#f38ba8", fg="#11111b").pack()

# Main Container
main_frame = tk.Frame(root, bg="#1E1E2E")
main_frame.pack(fill=tk.BOTH, expand=True, padx=30, pady=20)

# Input Section
input_frame = tk.Frame(main_frame, bg="#313244", bd=0, highlightthickness=1, highlightbackground="#45475a")
input_frame.pack(fill=tk.X, pady=(0, 20), ipadx=20, ipady=20)

locations = list(city_map.keys())

# Grid configuration for centering
input_frame.columnconfigure(0, weight=1)
input_frame.columnconfigure(1, weight=1)
input_frame.columnconfigure(2, weight=1)
input_frame.columnconfigure(3, weight=1)

tk.Label(input_frame, text="📍 Start Location:", font=label_font, bg="#313244", fg="#cdd6f4").grid(row=0, column=0, padx=10, pady=10, sticky="e")
start_var = tk.StringVar(value=locations[0])
start_dropdown = ttk.Combobox(input_frame, textvariable=start_var, values=locations, font=("Segoe UI", 12), state="readonly", width=15)
start_dropdown.grid(row=0, column=1, padx=10, pady=10, sticky="w")

tk.Label(input_frame, text="🏁 Destination:", font=label_font, bg="#313244", fg="#cdd6f4").grid(row=0, column=2, padx=10, pady=10, sticky="e")
goal_var = tk.StringVar(value=locations[-1])
goal_dropdown = ttk.Combobox(input_frame, textvariable=goal_var, values=locations, font=("Segoe UI", 12), state="readonly", width=15)
goal_dropdown.grid(row=0, column=3, padx=10, pady=10, sticky="w")

# Styling the dropdowns (ttk)
style = ttk.Style()
style.theme_use('clam')
style.configure("TCombobox", fieldbackground="#1E1E2E", background="#45475a", foreground="#cdd6f4", borderwidth=0)

# Search Button
search_btn = tk.Button(main_frame, text="🚀 ROUTE ALGORITHMS", font=btn_font, bg="#a6e3a1", fg="#11111b", 
                       activebackground="#94e2d5", activeforeground="#11111b", bd=0, cursor="hand2", padx=20, pady=10, command=run_algorithms)
search_btn.pack(pady=(0, 20))

# Output Console Section
console_frame = tk.Frame(main_frame, bg="#11111b", bd=2, highlightthickness=1, highlightbackground="#f38ba8")
console_frame.pack(fill=tk.BOTH, expand=True)

# Top bar of console
console_top = tk.Frame(console_frame, bg="#313244", height=25)
console_top.pack(fill=tk.X)
tk.Label(console_top, text=" Terminal Output", font=("Segoe UI", 9, "bold"), bg="#313244", fg="#a6adc8").pack(side=tk.LEFT, padx=10)

output_text = tk.Text(console_frame, font=console_font, bg="#11111b", fg="#a6adc8", wrap=tk.NONE, bd=0, padx=15, pady=15, state=tk.DISABLED)
output_text.pack(fill=tk.BOTH, expand=True)

# Tags for text styling
output_text.tag_configure("header", foreground="#89b4fa")
output_text.tag_configure("normal", foreground="#cdd6f4")
output_text.tag_configure("highlight", foreground="#f9e2af", font=tkfont.Font(family="Consolas", size=11, weight="bold"))
output_text.tag_configure("bold", font=tkfont.Font(family="Consolas", size=11, weight="bold"), foreground="#cba6f7")
output_text.tag_configure("success", foreground="#a6e3a1", font=tkfont.Font(family="Consolas", size=11, weight="bold"))
output_text.tag_configure("error", foreground="#f38ba8", font=tkfont.Font(family="Consolas", size=11, weight="bold"))

root.mainloop()
