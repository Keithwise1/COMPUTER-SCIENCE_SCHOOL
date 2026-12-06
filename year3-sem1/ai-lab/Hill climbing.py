from numpy import asarray, exp, sqrt, cos, e, pi
from numpy.random import randn, rand, seed

# Define the Ackley objective function
def objective(v):
    x, y = v
    return -20.0 * exp(-0.2 * sqrt(0.5 * (x**2 + y**2))) \
           - exp(0.5 * (cos(2 * pi * x) + cos(2 * pi * y))) + e + 20

# Check if a point is within the bounds
def in_bounds(point, bounds):
    for d in range(len(bounds)):
        if point[d] < bounds[d, 0] or point[d] > bounds[d, 1]:
            return False
    return True

# Hill Climbing Algorithm
def hillclimbing(objective, bounds, n_iterations, step_size):
    # Initialize a valid random solution
    solution = None
    while solution is None or not in_bounds(solution, bounds):
        solution = bounds[:, 0] + rand(len(bounds)) * (bounds[:, 1] - bounds[:, 0])
    
    # Evaluate initial solution
    solution_eval = objective(solution)

    # Run hill climbing
    for i in range(n_iterations):
        candidate = None
        while candidate is None or not in_bounds(candidate, bounds):
            candidate = solution + randn(len(bounds)) * step_size
        
        candidate_eval = objective(candidate)

        # Accept candidate if it's better or equal
        if candidate_eval <= solution_eval:
            solution, solution_eval = candidate, candidate_eval
            print(f'>{i} f({solution}) = {solution_eval:.5f}')

    return [solution, solution_eval]

# Main routine
seed(1)  # Set seed for reproducibility
bounds = asarray([[-5.0, 5.0], [-5.0, 5.0]])  # Input bounds
n_iterations = 1000  # Number of iterations
step_size = 0.05  # Step size

# Run the algorithm
best, score = hillclimbing(objective, bounds, n_iterations, step_size)
print('Done!')
print(f'f({best}) = {score:.5f}')
