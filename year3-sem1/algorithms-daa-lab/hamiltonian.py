class Graph:
    def __init__(self, vertices):
        self.V = vertices
        self.graph = [[0 for _ in range(vertices)] for _ in range(vertices)]

    # Check if this vertex can be added to the Hamiltonian Cycle
    def isSafe(self, v, pos, path):
        # Check if current vertex and last vertex in path are adjacent
        if self.graph[path[pos - 1]][v] == 0:
            return False

        # Check if current vertex has already been included in the path
        if v in path:
            return False

        return True

    # Recursive utility function to solve the Hamiltonian Cycle problem
    def hamCycleUtil(self, path, pos):
        # Base case: all vertices are included
        if pos == self.V:
            # And the last vertex is connected to the first
            return self.graph[path[pos - 1]][path[0]] == 1

        # Try all other vertices as the next candidate
        for v in range(1, self.V):
            if self.isSafe(v, pos, path):
                path[pos] = v

                if self.hamCycleUtil(path, pos + 1):
                    return True

                # Backtrack
                path[pos] = -1

        return False

    def hamCycle(self):
        path = [-1] * self.V
        path[0] = 0  # Start from vertex 0

        if not self.hamCycleUtil(path, 1):
            print("Solution does not exist\n")
            return False

        self.printSolution(path)
        return True

    def printSolution(self, path):
        print("Solution Exists: Following is one Hamiltonian Cycle:")
        for vertex in path:
            print(vertex, end=" ")
        print(path[0], "\n")  


g1 = Graph(5)
g1.graph = [
    [0, 1, 0, 1, 0],
    [1, 0, 1, 1, 1],
    [0, 1, 0, 0, 1],
    [1, 1, 0, 0, 1],
    [0, 1, 1, 1, 0],
]
g1.hamCycle()

# Example 2: Hamiltonian Cycle does NOT exist
g2 = Graph(5)
g2.graph = [
    [0, 1, 0, 1, 0],
    [1, 0, 1, 1, 1],
    [0, 1, 0, 0, 1],
    [1, 1, 0, 0, 0],
    [0, 1, 1, 0, 0],
]
g2.hamCycle()
