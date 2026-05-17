# Last-Mile Delivery Optimization using A* Algorithm
import json
import math
import os

# STEP 1: Define Node Class

class Node:
    def __init__(self, name, x, y):
        self.name = name
        self.x = x
        self.y = y
        self.neighbors = []

# STEP 2: Heuristic Function

def heuristic(a, b):
    return math.sqrt((a.x - b.x)**2 + (a.y - b.y)**2)


# STEP 3: A* Algorithm

def a_star(start, goal):
    open_list = []
    closed_list = []

    open_list.append((0, start, [start], 0))

    while open_list:
        open_list.sort(key=lambda x: x[0])
        f_cost, current_node, path, g_cost = open_list.pop(0)

        # Goal reached
        if current_node == goal:
            return path, g_cost

        closed_list.append(current_node)

        for neighbor in current_node.neighbors:
            if neighbor in closed_list:
                continue

            distance = heuristic(current_node, neighbor)
            new_g = g_cost + distance
            h = heuristic(neighbor, goal)
            new_f = new_g + h

            open_list.append((new_f, neighbor, path + [neighbor], new_g))

    return None, float('inf')

# STEP 4: Check & Load JSON


file_name = "data.json"

# Check if file exists
if not os.path.exists(file_name):
    print("⚠️ data.json not found! Creating default file...")

    default_data = {
        "nodes": [
            {"name": "A", "x": 0, "y": 0},
            {"name": "B", "x": 2, "y": 2},
            {"name": "C", "x": 4, "y": 0},
            {"name": "D", "x": 1, "y": 4},
            {"name": "E", "x": 3, "y": 4},
            {"name": "F", "x": 5, "y": 3}
        ],
        "edges": {
            "A": ["B", "D"],
            "B": ["A", "C", "E"],
            "C": ["B", "F"],
            "D": ["A", "E"],
            "E": ["B", "D", "F"],
            "F": ["C", "E"]
        }
    }

    # Create file automatically
    with open(file_name, "w") as f:
        json.dump(default_data, f, indent=4)

    print("data.json created automatically!\n")

# Now load JSON safely
with open(file_name) as file:
    data = json.load(file)
# STEP 5: Create Graph

nodes = {}

# Create nodes
for item in data["nodes"]:
    nodes[item["name"]] = Node(item["name"], item["x"], item["y"])

# Connect neighbors
for node_name, neighbor_list in data["edges"].items():
    nodes[node_name].neighbors = [nodes[n] for n in neighbor_list]

# STEP 6: Run Algorithm

start = nodes["A"]
goal = nodes["F"]

path, cost = a_star(start, goal)

# STEP 7: Display Output

print("\n Optimal Delivery Route:\n")

if path:
    for node in path:
        print(node.name, end=" -> ")
    print("END")

    print("\n📏 Total Distance:", round(cost, 2))
else:
    print(" No path found!")