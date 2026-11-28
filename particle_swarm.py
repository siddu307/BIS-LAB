
import random

def fitness(position):
    x, y = position
    return x**2 + y**2

num_particles = 10
num_iterations = 50
w = 0.5
c1 = 1.5
c2 = 1.5
bounds = (-10, 10)

particles = []
velocities = []
pbest = []

for i in range(num_particles):
    position = [
        random.uniform(bounds[0], bounds[1]),
        random.uniform(bounds[0], bounds[1])
    ]
    velocity = [
        random.uniform(-1, 1),
        random.uniform(-1, 1)
    ]

    particles.append(position)
    velocities.append(velocity)
    pbest.append(position[:])

gbest = min(pbest, key=fitness)

for iteration in range(num_iterations):
    for i in range(num_particles):
        if fitness(particles[i]) < fitness(pbest[i]):
            pbest[i] = particles[i][:]

        if fitness(pbest[i]) < fitness(gbest):
            gbest = pbest[i][:]

        for d in range(2):
            r1 = random.random()
            r2 = random.random()

            velocities[i][d] = (
                w * velocities[i][d]
                + c1 * r1 * (pbest[i][d] - particles[i][d])
                + c2 * r2 * (gbest[d] - particles[i][d])
            )

            particles[i][d] += velocities[i][d]

            particles[i][d] = max(
                bounds[0],
                min(bounds[1], particles[i][d])
            )

    for i in range(num_particles):
        if fitness(particles[i]) < fitness(pbest[i]):
            pbest[i] = particles[i][:]

        if fitness(pbest[i]) < fitness(gbest):
            gbest = pbest[i][:]

print("Optimal position (x, y):", gbest)
print("Minimum value found:", fitness(gbest))
