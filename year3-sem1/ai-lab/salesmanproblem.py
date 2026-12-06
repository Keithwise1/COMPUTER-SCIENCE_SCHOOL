from functools import lru_cache

# Adjacency matrix for the graph
graph = [
    [0, 10, 15, 20],   # Node 0 -> 1,2,3
    [10, 0, 35, 25],   # Node 1 -> 0,2,3
    [15, 35, 0, 30],   # Node 2 -> 0,1,3
    [20, 25, 30, 0]    # Node 3 -> 0,1,2
]

n = len(graph)  # Number of cities

# Memoization with cache to avoid recomputation
@lru_cache(maxsize=None)
def tsp(mask, pos):
    """
    mask: bits representing visited cities
    pos: current city
    """
    if mask == (1 << n) - 1:
        return graph[pos][0]  # Return to start (0)

    ans = float('inf')
    for city in range(n):
        if (mask & (1 << city)) == 0:  # If city not visited
            new_cost = graph[pos][city] + tsp(mask | (1 << city), city)
            ans = min(ans, new_cost)
    return ans

# Starting the tour from city 0
min_cost = tsp(1, 0)
print(f"Minimum cost of visiting all cities: {min_cost}")
