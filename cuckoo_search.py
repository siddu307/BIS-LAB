import random
import networkx as nx
import numpy as np
import math
import datetime
import pandas as pd


class Cuckoo:
    def __init__(self, path, graph, eps=0.9):
        self.path = path
        self.G = graph
        self.nodes = list(graph.nodes)
        self.eps = eps
        self.fitness = self.calculate_fitness()

    def calculate_fitness(self):
        cost = 0

        for i in range(len(self.path) - 1):
            u = self.path[i]
            v = self.path[i + 1]

            if self.G.has_edge(u, v):
                cost += self.G[u][v]['weight']

        fitness = np.power(abs(cost + self.eps), 2)
        return fitness

    def generate_new_path(self):
        nodes = list(self.G.nodes)
        start_node = nodes[0]
        end_node = nodes[-1]

        all_paths = list(nx.all_simple_paths(
            self.G, start_node, end_node
        ))

        for i in range(len(all_paths)):
            if len(all_paths[i]) < len(nodes):
                remaining = [
                    n for n in nodes if n not in all_paths[i]
                ]
                random.shuffle(remaining)
                all_paths[i] += remaining

        return random.choice(all_paths)


class CuckooSearch:
    def __init__(self, graph, num_cuckoos, max_iterations, beta):
        self.G = graph
        self.nodes = list(graph.nodes)
        self.num_cuckoos = num_cuckoos
        self.max_iterations = max_iterations
        self.beta = beta

        self.cuckoos = [
            Cuckoo(random.sample(self.nodes, len(self.nodes)), self.G)
            for _ in range(num_cuckoos)
        ]

        self.test_results = []
        self.test_cases = 0

    def levy_flight(self):
        sigma = (
            math.gamma(1 + self.beta) *
            np.sin(np.pi * self.beta / 2) /
            (math.gamma((1 + self.beta) / 2) *
             self.beta * 2 ** ((self.beta - 1) / 2))
        ) ** (1 / self.beta)

        u = np.random.normal(0, sigma, 1)
        v = np.random.normal(0, 1, 1)

        step = u / (abs(v) ** (1 / self.beta))
        return step

    def optimize(self):
        for iteration in range(self.max_iterations):

            for j in range(self.num_cuckoos):
                current = self.cuckoos[j]

                step = self.levy_flight()

                new_path = current.generate_new_path()
                new_cuckoo = Cuckoo(new_path, self.G)

                if new_cuckoo.fitness > current.fitness:
                    self.cuckoos[j] = new_cuckoo
                    self.test_cases += 1

            self.cuckoos.sort(
                key=lambda x: x.fitness, reverse=True
            )

            best_path = self.cuckoos[0].path
            best_fitness = self.cuckoos[0].fitness

            self.test_results.append(
                [iteration + 1, best_fitness, self.test_cases]
            )

        last_node = self.nodes[-1]
        last_index = best_path.index(last_node) + 1

        return best_path[:last_index], best_fitness


if __name__ == "__main__":

    G = nx.DiGraph()

    # Add graph nodes
    G.add_nodes_from(range(11))

    edges = [
        (0, 1, {'weight': 1}),
        (1, 3, {'weight': 2}),
        (1, 2, {'weight': 1}),
        (2, 4, {'weight': 2}),
        (3, 2, {'weight': 2}),
        (3, 4, {'weight': 1}),
        (3, 5, {'weight': 2}),
        (3, 7, {'weight': 4}),
        (4, 5, {'weight': 1}),
        (4, 6, {'weight': 2}),
        (5, 7, {'weight': 2}),
        (5, 8, {'weight': 3}),
        (6, 7, {'weight': 1}),
        (6, 8, {'weight': 2}),
        (7, 9, {'weight': 2}),
        (8, 10, {'weight': 2}),
        (9, 10, {'weight': 1})
    ]

    G.add_edges_from(edges)

    csa = CuckooSearch(
        G, num_cuckoos=30,
        max_iterations=1000, beta=0.27
    )

    start = datetime.datetime.now()

    best_path, best_fitness = csa.optimize()

    end = datetime.datetime.now()
    csa_time = end - start

    results = pd.DataFrame(
        csa.test_results,
        columns=["iterations", "fitness_value", "test_cases"]
    )

    print("Optimal path:", best_path)
    print("Optimal path cost:", best_fitness)
    print("CSA total Exec time:", csa_time.total_seconds())

    results.to_csv("csa_test_data_results.csv", index=False)
