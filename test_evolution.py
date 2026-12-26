from evolution.population import Population
from evolution.genetic_algorithm import GeneticAlgorithm


# STEP 1: Create Generation 1
population = Population(
    population_size=20,
    input_size=5
)

print("Generation 1 Created!")
print("Population Size:", len(population.networks))


# STEP 2: Create Genetic Algorithm
ga = GeneticAlgorithm()


# STEP 3: Temporary fitness scores
fitness_scores = []

for i in range(20):

    distance = (i + 1) * 100
    survival_time = (i + 1) * 2

    fitness = ga.calculate_fitness(
        distance,
        survival_time
    )

    fitness_scores.append(fitness)


print("\nGeneration 1 Fitness Scores:")
print(fitness_scores)


# STEP 4: Find Best AI
best_index = ga.select_best(fitness_scores)

print("\nBest AI Driver:", best_index + 1)
print("Best Fitness:", fitness_scores[best_index])


# STEP 5: Create Generation 2
new_parameters = ga.create_new_population(
    population,
    fitness_scores
)


# STEP 6: Update Population
population.update_population(new_parameters)


print("\nGeneration 2 Created!")
print("New Population Size:", len(population.networks))


# STEP 7: Verify Parameters
for i, brain in enumerate(population.networks):

    print(
        f"AI Driver {i + 1}:",
        len(brain.get_parameters()),
        "parameters"
    )