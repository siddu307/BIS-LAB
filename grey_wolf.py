import numpy as np


def initialize_wolves(search_space, num_wolves):
    dimensions = len(search_space)
    wolves = np.zeros((num_wolves, dimensions))

    for i in range(num_wolves):
        wolves[i] = np.random.uniform(
            search_space[:, 0], search_space[:, 1]
        )

    return wolves


# Sphere function used as the example fitness function
def fitness_function(x):
    return np.sum(x ** 2)


def gwo_algorithm(search_space, num_wolves, max_iterations):

    dimensions = len(search_space)

    wolves = initialize_wolves(search_space, num_wolves)

    alpha = np.zeros(dimensions)
    beta = np.zeros(dimensions)
    gamma = np.zeros(dimensions)

    for iteration in range(max_iterations):

        a = 2 - (iteration / max_iterations) * 2

        fitness = np.array([
            fitness_function(w) for w in wolves
        ])

        order = np.argsort(fitness)

        alpha = wolves[order[0]].copy()
        beta = wolves[order[1]].copy()
        gamma = wolves[order[2]].copy()

        for i in range(num_wolves):
            for j in range(dimensions):

                r1, r2 = np.random.random(2)
                A1 = 2 * a * r1 - a
                C1 = 2 * r2

                D1 = abs(C1 * alpha[j] - wolves[i, j])
                X1 = alpha[j] - A1 * D1

                r1, r2 = np.random.random(2)
                A2 = 2 * a * r1 - a
                C2 = 2 * r2

                D2 = abs(C2 * beta[j] - wolves[i, j])
                X2 = beta[j] - A2 * D2

                r1, r2 = np.random.random(2)
                A3 = 2 * a * r1 - a
                C3 = 2 * r2

                D3 = abs(C3 * gamma[j] - wolves[i, j])
                X3 = gamma[j] - A3 * D3

                wolves[i, j] = (X1 + X2 + X3) / 3

        wolves = np.clip(
            wolves, search_space[:, 0], search_space[:, 1]
        )

    fitness = [fitness_function(w) for w in wolves]
    best = wolves[np.argmin(fitness)]

    return best


# Example usage
search_space = np.array([
    [-5, 5],
    [-5, 5]
])

num_wolves = 10
max_iterations = 100

optimal_solution = gwo_algorithm(
    search_space, num_wolves, max_iterations
)

print("Optimal Solution:", optimal_solution)
print("Minimum Fitness:", fitness_function(optimal_solution))
