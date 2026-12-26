from evolution.population import Population
from evolution.genetic_algorithm import GeneticAlgorithm


class Trainer:

    def __init__(self, population_size=20, input_size=5):

        self.population = Population(
            population_size=population_size,
            input_size=input_size
        )

        self.ga = GeneticAlgorithm()

        self.generation = 1

        self.fitness_scores = []

    def evaluate_population(self, results):

        self.fitness_scores = []

        for result in results:

            fitness = self.ga.calculate_fitness(
                distance=result["distance"],
                survival_time=result["survival_time"],
                laps=result["laps"]
            )

            self.fitness_scores.append(fitness)

        return self.fitness_scores
    
    def evolve(self):

        # Create new generation parameters
        new_parameters = self.ga.create_new_population(
            self.population,
            self.fitness_scores
        )

        # Assign new parameters to neural networks
        self.population.update_population(new_parameters)

        # Move to next generation
        self.generation += 1

        print("\n-----------------------------")
        print(f"GENERATION {self.generation} CREATED!")
        print("-----------------------------")

        print("Total AI Drivers:", self.population.population_size)
        print("Parameters per AI:", len(new_parameters[0]))
    
if __name__ == "__main__":

    trainer = Trainer(population_size=20, input_size=5)

    # Create sample performance results for 20 AI drivers
    results = []

    for i in range(20):

        results.append({
            "distance": (i + 1) * 100,
            "survival_time": (i + 1) * 2,
            "laps": i // 5
        })

    # Generation 1 evaluation
    fitness_scores = trainer.evaluate_population(results)

    print("Generation 1 Fitness Scores:")

    for i, score in enumerate(fitness_scores):
        print(f"AI Driver {i + 1}: {score}")

    # Find best AI
    best_index = trainer.ga.select_best(fitness_scores)

    print("\nBest AI Driver:", best_index + 1)
    print("Best Fitness:", fitness_scores[best_index])

    # Create Generation 2
    trainer.evolve()

    print("Current Generation:", trainer.generation)