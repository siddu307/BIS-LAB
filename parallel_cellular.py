
import random
import math

def fitness(x):
    return x * math.sin(10 * math.pi * x) + 2

def decode_chromosome(chromosome):
    decimal = int("".join(map(str, chromosome)), 2)
    return -1 + (decimal / (2**len(chromosome) - 1)) * 3

def create_cell_grid(rows, cols, gene_length):
    grid = []
    for i in range(rows):
        row = []
        for j in range(cols):
            chromosome = [
                random.randint(0, 1)
                for k in range(gene_length)
            ]
            row.append(chromosome)
        grid.append(row)
    return grid

def get_neighbours(grid, i, j):
    rows = len(grid)
    cols = len(grid[0])
    neighbours = []

    for di in [-1, 0, 1]:
        for dj in [-1, 0, 1]:
            ni = i + di
            nj = j + dj

            if (0 <= ni < rows and
                0 <= nj < cols and
                (di != 0 or dj != 0)):
                neighbours.append(grid[ni][nj])

    return neighbours

def crossover(p1, p2):
    if random.random() < 0.8:
        point = random.randint(1, len(p1) - 1)
        child = p1[:point] + p2[point:]
        return child
    return p1[:]

def mutate(child):
    for i in range(len(child)):
        if random.random() < 0.02:
            child[i] = 1 - child[i]
    return child

rows = 10
cols = 10
gene_length = 16
iterations = 100

grid = create_cell_grid(rows, cols, gene_length)

best_x = -1
best_fitness = float('-inf')

for generation in range(iterations):
    new_grid = []

    for i in range(rows):
        new_row = []

        for j in range(cols):
            neighbours = get_neighbours(grid, i, j)

            neighbours.sort(
                key=lambda chromosome:
                fitness(decode_chromosome(chromosome)),
                reverse=True
            )

            p1 = neighbours[0]
            p2 = neighbours[1] if len(neighbours) > 1 else p1

            child = crossover(p1, p2)
            child = mutate(child)

            new_row.append(child)

        new_grid.append(new_row)

    grid = new_grid

    for i in range(rows):
        for j in range(cols):
            x = decode_chromosome(grid[i][j])
            fit = fitness(x)

            if fit > best_fitness:
                best_fitness = fit
                best_x = x

print("Optimization Results:")
print("Grid Dimension:", rows, "x", cols)
print("Best X Found:", best_x)
print("Maximum f(x) Value:", best_fitness)
