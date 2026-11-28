
import random
import math

def fitness(x):
    return x * math.sin(10 * math.pi * x) + 2

def decode(chromosome):
    decimal = int("".join(map(str, chromosome)), 2)
    return -1 + (decimal / (2**len(chromosome) - 1)) * 3

def create_population(size, length):
    population = []
    for i in range(size):
        chromosome = [random.randint(0, 1) for j in range(length)]
        population.append(chromosome)
    return population

def select(population, k=3):
    candidates = random.sample(population, k)
    return max(candidates, key=lambda x: fitness(decode(x)))

def crossover(p1, p2):
    if random.random() < 0.8:
        point = random.randint(1, len(p1) - 1)
        c1 = p1[:point] + p2[point:]
        c2 = p2[:point] + p1[point:]
        return c1, c2
    return p1[:], p2[:]

def mutate(child):
    for i in range(len(child)):
        if random.random() < 0.01:
            child[i] = 1 - child[i]
    return child

population_size = 50
chromosome_length = 16
generations = 100

population = create_population(population_size, chromosome_length)

for generation in range(generations):
    new_population = []

    for i in range(population_size // 2):
        p1 = select(population)
        p2 = select(population)

        c1, c2 = crossover(p1, p2)

        c1 = mutate(c1)
        c2 = mutate(c2)

        new_population.append(c1)
        new_population.append(c2)

    population = new_population

best = max(population, key=lambda x: fitness(decode(x)))

x = decode(best)

print("Best x found:", x)
print("Maximum fitness found:", fitness(x))
