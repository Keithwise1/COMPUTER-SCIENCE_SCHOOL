import copy  # Importing the copy module to handle deep copy of the puzzle state
from heapq import heappush, heappop  # Importing heapq to implement a priority queue (min-heap)

n = 3  # Size of the puzzle (3x3 grid)

# Arrays to represent the possible directions for the empty tile movement (up, left, down, right)
row = [1, 0, -1, 0]  # Movement in the vertical direction
col = [0, -1, 0, 1]  # Movement in the horizontal direction

# PriorityQueue class to manage nodes in the A* search algorithm
class PriorityQueue:
    def __init__(self):
        self.heap = []  # Initialize an empty heap (priority queue)

    # Push a node into the priority queue
    def push(self, k):
        heappush(self.heap, k)

    # Pop the node with the lowest cost from the priority queue
    def pop(self):
        return heappop(self.heap)

    # Check if the priority queue is empty
    def empty(self):
        return self.heap == []

# Node class to represent each state of the puzzle
class Node:
    def __init__(self, mat, x, y, level, parent):
        self.mat = mat  # Current state of the puzzle
        self.x = x  # Row index of the empty tile
        self.y = y  # Column index of the empty tile
        self.level = level  # Number of moves so far
        self.parent = parent  # Parent node

        # Calculate cost using heuristic
        self.cost = self.calculate_cost()

    # Define comparison operators for the priority queue
    def __lt__(self, nxt):
        return self.cost < nxt.cost

    # Heuristic function to calculate the number of misplaced tiles
    def calculate_cost(self):
        count = 0
        for i in range(n):
            for j in range(n):
                if self.mat[i][j] != 0 and self.mat[i][j] != goal[i][j]:
                    count += 1
        return count + self.level

# Function to print the puzzle state
def print_matrix(mat):
    for i in range(n):
        for j in range(n):
            print(mat[i][j], end=' ')
        print()
    print()

# Check if the position is valid (within the grid)
def is_safe(x, y):
    return 0 <= x < n and 0 <= y < n

# A* algorithm to solve the puzzle
def solve(initial, x, y):
    pq = PriorityQueue()
    root = Node(initial, x, y, 0, None)
    pq.push(root)

    while not pq.empty():
        min_node = pq.pop()

        # If goal is reached, print the path
        if min_node.cost - min_node.level == 0:
            path = []
            while min_node:
                path.append(min_node)
                min_node = min_node.parent
            path.reverse()
            for node in path:
                print_matrix(node.mat)
            return

        # Generate all possible child nodes
        for i in range(4):
            new_x = min_node.x + row[i]
            new_y = min_node.y + col[i]

            if is_safe(new_x, new_y):
                new_mat = copy.deepcopy(min_node.mat)
                new_mat[min_node.x][min_node.y], new_mat[new_x][new_y] = new_mat[new_x][new_y], new_mat[min_node.x][min_node.y]
                child = Node(new_mat, new_x, new_y, min_node.level + 1, min_node)
                pq.push(child)

# Initial and goal states of the puzzle
initial = [[1, 2, 3],
           [5, 6, 0],
           [7, 8, 4]]

goal = [[1, 2, 3],
        [5, 8, 6],
        [0, 7, 4]]

# Coordinates of the empty tile (0)
x, y = 1, 2

# Solve the puzzle using A* algorithm
solve(initial, x, y)
