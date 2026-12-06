def layout(N, C, L):
    from collections import defaultdict

    # Build adjacency list
    adjacency = defaultdict(set)
    for a, b in L:
        adjacency[a].add(b)
        adjacency[b].add(a)

    assignment = {}

    def is_valid(guest, table):
        for neighbor in adjacency[guest]:
            if assignment.get(neighbor) == table:
                return False
        return True

    def backtrack(guest):
        if guest == N:
            return True

        for table in range(C):
            if is_valid(guest, table):
                assignment[guest] = table
                if backtrack(guest + 1):
                    return True
                del assignment[guest]

        return False

    if backtrack(0):
        return assignment
    else:
        return False



if __name__ == "__main__":
    print("Test 1:")
    result = layout(2, 2, [(0, 1), (2, 3)])
    print(result)  # Example output: {0: 0, 1: 1, 2: 0, 3: 1}

    print("\nTest 2:")
    result = layout(3, 2, [(0, 1), (1, 2), (2, 0)])
    print(result)  
