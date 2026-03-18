import random

def fitness(x):
    x1, x2 = x
    return 100*(x1 - x2)**2 + (1 - x1)**2

def run_pso():
    num_particles = 10
    iterations = 30

    w, c1, c2 = 0.5, 1, 2

    particles = [[random.uniform(-5, 5), random.uniform(-5, 5)] for _ in range(num_particles)]
    velocities = [[0, 0] for _ in range(num_particles)]

    pbest = particles[:]
    gbest = min(particles, key=fitness)

    history = []  # store positions for visualization

    for _ in range(iterations):
        step = []
        for i in range(num_particles):
            r1, r2 = random.random(), random.random()

            for d in range(2):
                velocities[i][d] = (w * velocities[i][d] +
                                    c1 * r1 * (pbest[i][d] - particles[i][d]) +
                                    c2 * r2 * (gbest[d] - particles[i][d]))

                particles[i][d] += velocities[i][d]

            if fitness(particles[i]) < fitness(pbest[i]):
                pbest[i] = particles[i]

            step.append(particles[i][:])

        gbest = min(pbest, key=fitness)
        history.append(step)

    return gbest, fitness(gbest), history