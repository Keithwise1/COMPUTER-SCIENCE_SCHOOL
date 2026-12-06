# Define the graph as a dictionary
graph = {
    'A': ['B', 'C'],
    'B': ['D', 'E'],
    'C': ['F'],
    'D': [],
    'E': ['F'],
    'F': []
}

# List to keep track of visited nodes
visited = []

# Initialize a queue
queue = []

# BFS function
def bfs(visited, graph, node):
    # Mark the node as visited and add to queue
    visited.append(node)
    queue.append(node)

    # Loop while the queue is not empty
    while queue:
        # Pop the first node from the queue
        s = queue.pop(0)
        print(s, end=" ")

        # Visit all the unvisited neighbors of the current node
        for neighbour in graph[s]:
            if neighbour not in visited:
                visited.append(neighbour)
                queue.append(neighbour)

# Call the BFS function starting from node 'A'
bfs(visited, graph, 'C')
