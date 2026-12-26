from neural_network.model import NeuralNetwork


class Population:

    def __init__(self, population_size, input_size):

        self.population_size = population_size
        self.networks = []

        for i in range(population_size):

            brain = NeuralNetwork(input_size)

            self.networks.append(brain)

    def update_population(self, new_parameters):

        for i in range(self.population_size):

            self.networks[i].set_parameters(
                new_parameters[i]
            )


if __name__ == "__main__":

    population = Population(
        population_size=20,
        input_size=5
    )

    print("Population Size:", len(population.networks))

    for i, brain in enumerate(population.networks):

        print(
            f"AI Driver {i + 1}:",
            len(brain.get_parameters()),
            "parameters"
        )