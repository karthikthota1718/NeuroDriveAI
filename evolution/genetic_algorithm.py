import numpy as np


class GeneticAlgorithm:

    def calculate_fitness(self, distance, survival_time, laps):

        fitness = (
            distance +
            (survival_time * 0.5) +
            (laps * 1000)
        )

        return fitness

    # Select the best AI driver
    def select_best(self, fitness_scores):

        best_index = fitness_scores.index(max(fitness_scores))

        return best_index

    # Tournament Selection
    def select_parent(self, fitness_scores, tournament_size=3):

        candidates = np.random.choice(
            len(fitness_scores),
            tournament_size,
            replace=False
        )

        best_candidate = max(
            candidates,
            key=lambda index: fitness_scores[index]
        )

        return best_candidate

    # Crossover
    def crossover(self, parent1, parent2):

        point = len(parent1) // 2

        child = np.concatenate((
            parent1[:point],
            parent2[point:]
        ))

        return child

    # Mutation
    def mutate(self, parameters, mutation_rate=0.1):

        mutated = parameters.copy()

        for i in range(len(mutated)):

            if np.random.random() < mutation_rate:

                mutated[i] += np.random.normal(0, 0.1)

        return mutated

    # Create New Generation
    def create_new_population(self, population, fitness_scores):

        new_population = []

        # Elitism: Preserve the best AI
        best_index = self.select_best(fitness_scores)

        best_parameters = population.networks[best_index].get_parameters()

        new_population.append(best_parameters.copy())

        # Create remaining AI drivers
        while len(new_population) < population.population_size:

            # Select parents using Tournament Selection
            parent1_index = self.select_parent(fitness_scores)

            parent2_index = self.select_parent(fitness_scores)

            # Avoid selecting the same parent twice
            while parent2_index == parent1_index:

                parent2_index = self.select_parent(fitness_scores)

            # Get parent parameters
            parent1 = population.networks[parent1_index].get_parameters()

            parent2 = population.networks[parent2_index].get_parameters()

            # Crossover
            child = self.crossover(parent1, parent2)

            # Mutation
            child = self.mutate(child)

            new_population.append(child)

        return new_population


if __name__ == "__main__":

    ga = GeneticAlgorithm()

    fitness = ga.calculate_fitness(
        distance=1500,
        survival_time=60,
        laps=2
    )

    print("Distance: 1500")
    print("Survival Time: 60")
    print("Laps: 2")
    print("Fitness Score:", fitness)