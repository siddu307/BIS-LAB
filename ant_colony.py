
import random
import matplotlib.pyplot as plt

cities = ['A', 'B', 'C', 'D', 'E']

distances = [
    [0, 100, 60, 50, 70],
    [100, 0, 60, 70, 60],
    [60, 60, 0, 90, 40],
    [50, 70, 90, 0, 150],
    [70, 60, 40, 150, 0]
]

num_ants = 5
iterations = 100
alpha = 1.0
beta = 2.0
rho = 0.5
Q = 100
initial_pheromone = 0.2

n = len(cities)

pheromone = [
    [initial_pheromone if i != j else 0 for j in range(n)]
    for i in range(n)
]

heuristic = [
    [1 / distances[i][j] if i != j else 0 for j in range(n)]
    for i in range(n)
]

best_path = None
best_distance = float('inf')

for iteration in range(iterations):
    all_paths = []

    for ant in range(num_ants):
        start = random.randint(0, n - 1)
        path = [start]
        unvisited = list(range(n))
        unvisited.remove(start)

        while unvisited:
            current = path[-1]

            probabilities = [
                (pheromone[current][j] ** alpha) *
                (heuristic[current][j] ** beta)
                for j in unvisited
            ]

            total = sum(probabilities)
            probabilities = [p / total for p in probabilities]

            next_city = random.choices(
                unvisited, weights=probabilities
            )[0]

            path.append(next_city)
            unvisited.remove(next_city)

        path.append(start)

        distance = sum(
            distances[path[i]][path[i + 1]]
            for i in range(len(path) - 1)
        )

        all_paths.append((path, distance))

        if distance < best_distance:
            best_distance = distance
            best_path = path[:]

    for i in range(n):
        for j in range(n):
            pheromone[i][j] *= (1 - rho)

    for path, distance in all_paths:
        deposit = Q / distance

        for i in range(len(path) - 1):
            a = path[i]
            b = path[i + 1]
            pheromone[a][b] += deposit
            pheromone[b][a] += deposit

print("Best Path Found:",
      " -> ".join(cities[i] for i in best_path))

print("Best Path Distance:", best_distance)

pos = {
    'A': (2, 2),
    'B': (1, 4),
    'C': (0, 2),
    'D': (1, 0),
    'E': (3, 0)
}

plt.figure(figsize=(8, 6))

best_edges = {
    tuple(sorted((best_path[i], best_path[i + 1])))
    for i in range(len(best_path) - 1)
}

for i in range(n):
    for j in range(i + 1, n):
        a = cities[i]
        b = cities[j]

        if (i, j) in best_edges:
            color = 'red'
            width = 3
        else:
            color = 'gray'
            width = 1

        plt.plot(
            [pos[a][0], pos[b][0]],
            [pos[a][1], pos[b][1]],
            color=color,
            linewidth=width
        )

        mid_x = (pos[a][0] + pos[b][0]) / 2
        mid_y = (pos[a][1] + pos[b][1]) / 2

        plt.text(
            mid_x, mid_y,
            str(distances[i][j]),
            fontsize=10,
            color='blue'
        )

for city, (x, y) in pos.items():
    plt.scatter(x, y, s=700, color='skyblue', edgecolors='black')
    plt.text(
        x, y, city,
        ha='center',
        va='center',
        fontsize=12,
        fontweight='bold'
    )

plt.title("Ant Colony Optimization - Best Route")
plt.axis('off')
plt.show()
