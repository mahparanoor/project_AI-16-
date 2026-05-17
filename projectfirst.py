# A* Algorithm for Last-Mile Delivery Optimization
import math
# STEP 1: Create Node (Location)

class Node:
    def __init__(self, name, x, y):
        self.name = name        # Name of location (A, B, etc.)
        self.x = x              # X coordinate
        self.y = y              # Y coordinate
        self.neighbors = []     # Connected nodes (roads)

# STEP 2: Heuristic Function
# (Straight-line distance)

def heuristic(a, b):
    return math.sqrt((a.x - b.x)**2 + (a.y - b.y)**2)

# STEP 3: A* Algorithm
def a_star(start, goal):
    open_list = []   # Nodes to explore
    closed_list = [] # Already explored nodes

    # Add start node
    open_list.append((0, start, [start], 0))
    # (f_cost, current_node, path, g_cost)

    while open_list:
        # Sort nodes by lowest cost
        open_list.sort(key=lambda x: x[0])
        current = open_list.pop(0)

        f_cost, current_node, path, g_cost = current

        # Goal reached
        if current_node == goal:
            return path, g_cost

        closed_list.append(current_node)

        # Explore neighbors
        for neighbor in current_node.neighbors:
            if neighbor in closed_list:
                continue

            # Cost from current to neighbor
            distance = heuristic(current_node, neighbor)

            new_g = g_cost + distance
            h = heuristic(neighbor, goal)
            new_f = new_g + h

            open_list.append((new_f, neighbor, path + [neighbor], new_g))

    return None, float('inf')

# STEP 4: Create Graph (Map)

A = Node("A", 0, 0)
B = Node("B", 2, 2)
C = Node("C", 4, 0)
D = Node("D", 1, 4)
E = Node("E", 3, 4)
F = Node("F", 5, 3)

# Connect nodes (roads)
A.neighbors = [B, D]
B.neighbors = [A, C, E]
C.neighbors = [B, F]
D.neighbors = [A, E]
E.neighbors = [B, D, F]
F.neighbors = [C, E]

# STEP 5: Run Simulation

start = A
goal = F

path, cost = a_star(start, goal)


# STEP 6: Show Results

print("Optimal Delivery Route:")

if path:
    for node in path:
        print(node.name, end=" -> ")
    print("END")

    print("Total Distance:", round(cost, 2))
else:
    print("No path found!")