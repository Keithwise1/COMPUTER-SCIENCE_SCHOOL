from queue import PriorityQueue  # Import PriorityQueue to manage states

# Base class for State
class State(object):
    def __init__(self, value, parent, start=0, goal=0):
        self.children = []            # List of children states
        self.parent = parent          # Parent state
        self.value = value            # Current string
        self.dist = 0                 # Heuristic distance

        if parent:
            self.start = parent.start
            self.goal = parent.goal
            self.path = parent.path[:]
            self.path.append(value)
        else:
            self.start = start
            self.goal = goal
            self.path = [value]

    def create_children(self):
        pass  # To be implemented by subclass

    def get_distance(self):
        pass  # To be implemented by subclass

# Subclass for State specialized for string puzzles
class StateString(State):
    def __init__(self, value, parent, start=0, goal=0):
        super(StateString, self).__init__(value, parent, start, goal)
        self.dist = self.get_distance()

    def get_distance(self):
        if self.value == self.goal:
            return 0
        dist = 0
        for i in range(len(self.goal)):
            letter = self.goal[i]
            dist += abs(i - self.value.index(letter))
        return dist

    def create_children(self):
        if not self.children:
            for i in range(len(self.goal) - 1):
                val = self.value
                # Swap adjacent characters
                val = val[:i] + val[i + 1] + val[i] + val[i + 2:]
                child = StateString(val, self)
                self.children.append(child)

# A* Solver for the string puzzle
class AStarSolver:
    def __init__(self, start, goal):
        self.path = []
        self.visited_queue = []
        self.priority_queue = PriorityQueue()
        self.start = start
        self.goal = goal

    def solve(self):
        start_state = StateString(self.start, None, self.start, self.goal)
        count = 0
        self.priority_queue.put((0, count, start_state))

        while not self.path and self.priority_queue.qsize():
            closest_child = self.priority_queue.get()[2]
            closest_child.create_children()
            self.visited_queue.append(closest_child.value)

            for child in closest_child.children:
                if child.value not in self.visited_queue:
                    count += 1
                    if not child.dist:
                        self.path = child.path
                        break
                    self.priority_queue.put((child.dist, count, child))

        if not self.path:
            print(f"Goal '{self.goal}' is not possible!")

        return self.path

# Main block to test the solver
if __name__ == "__main__":
    start1 = "BHANU"
    goal1 = "NHUBA"
    print("Starting...")
    solver = AStarSolver(start1, goal1)
    solution = solver.solve()
    for i, step in enumerate(solution):
        print(f"{i}) {step}")
