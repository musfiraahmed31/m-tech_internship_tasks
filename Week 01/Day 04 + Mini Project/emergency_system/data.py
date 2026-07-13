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
