import numpy as np
from neural_network.activation import relu, tanh, sigmoid


class Neuron:

    def __init__(self, input_size):

        # Initialize weights
        self.weights = np.random.randn(input_size)

        # Initialize bias
        self.bias = np.random.randn()

    def forward(self, inputs):

        # Weighted sum
        z = np.dot(inputs, self.weights) + self.bias

        # Activation
        output = relu(z)

        return output
    
class Layer:

    def __init__(self, input_size, neuron_count):

        self.neurons = []

        for i in range(neuron_count):

            neuron = Neuron(input_size)

            self.neurons.append(neuron)

    def forward(self, inputs):

        outputs = []

        for neuron in self.neurons:

            result = neuron.forward(inputs)

            outputs.append(result)

        return np.array(outputs)
    
class OutputLayer:

    def __init__(self, input_size):

        self.steering_neuron = Neuron(input_size)
        self.throttle_neuron = Neuron(input_size)

    def forward(self, inputs):

        steering_raw = np.dot(inputs,self.steering_neuron.weights) + self.steering_neuron.bias

        throttle_raw = np.dot(inputs,self.throttle_neuron.weights) + self.throttle_neuron.bias

        steering = tanh(steering_raw)
        
        throttle = sigmoid(throttle_raw)

        return np.array([steering, throttle])
    
class NeuralNetwork:

    def __init__(self, input_size):

        # First hidden layer: 5 → 8
        self.hidden_layer1 = Layer(input_size, 8)

        # Second hidden layer: 8 → 8
        self.hidden_layer2 = Layer(8, 8)

        # Output layer: 8 → 2
        self.output_layer = OutputLayer(8)

    def forward(self, inputs):

        # First hidden layer
        output1 = self.hidden_layer1.forward(inputs)

        # Second hidden layer
        output2 = self.hidden_layer2.forward(output1)

        # Final output
        final_output = self.output_layer.forward(output2)

        return final_output
    
    def get_parameters(self):

        parameters = []

        # Hidden Layer 1
        for neuron in self.hidden_layer1.neurons:

            parameters.extend(neuron.weights)
            parameters.append(neuron.bias)

        # Hidden Layer 2
        for neuron in self.hidden_layer2.neurons:

            parameters.extend(neuron.weights)
            parameters.append(neuron.bias)

        # Output Layer
        output_neurons = [
            self.output_layer.steering_neuron,
            self.output_layer.throttle_neuron
        ]

        for neuron in output_neurons:

            parameters.extend(neuron.weights)
            parameters.append(neuron.bias)

        return np.array(parameters)
    
    def set_parameters(self, parameters):

        parameters = np.asarray(parameters, dtype=float)

        if len(parameters) != 138:
            raise ValueError(
                f"Expected 138 parameters, got {len(parameters)}"
            )

        index = 0

        # Hidden Layer 1
        for neuron in self.hidden_layer1.neurons:

            weight_count = len(neuron.weights)

            neuron.weights = parameters[
                index:index + weight_count
            ].copy()

            index += weight_count

            neuron.bias = parameters[index]

            index += 1

        # Hidden Layer 2
        for neuron in self.hidden_layer2.neurons:

            weight_count = len(neuron.weights)

            neuron.weights = parameters[
                index:index + weight_count
            ].copy()

            index += weight_count

            neuron.bias = parameters[index]

            index += 1

        # Output Layer
        output_neurons = [
            self.output_layer.steering_neuron,
            self.output_layer.throttle_neuron
        ]

        for neuron in output_neurons:

            weight_count = len(neuron.weights)

            neuron.weights = parameters[
                index:index + weight_count
            ].copy()

            index += weight_count

            neuron.bias = parameters[index]

            index += 1
        
if __name__ == "__main__":

    inputs = np.array([0.75, 0.60, 0.90, 0.45, 0.50])

    # Create complete neural network
    brain = NeuralNetwork(input_size=5)

    # Pass inputs through the network
    predictions = brain.forward(inputs)
    parameters = brain.get_parameters()

    # Extract original parameters
    original = brain.get_parameters()

    # Change parameters temporarily
    modified = original + 1

    # Assign modified parameters
    brain.set_parameters(modified)

    # Extract again
    updated = brain.get_parameters()

    print("Original First 5:", original[:5])
    print("Updated First 5:", updated[:5])

    print("Updated Parameter Count:", len(updated))

    print("Total Parameters:", len(parameters))
    print("Parameter Shape:", parameters.shape)
    print("First 10 Parameters:", parameters[:10])

    print("Sensor Inputs:", inputs)

    print("Steering:", predictions[0])

    print("Throttle:", predictions[1])

    print("Output Shape:", predictions.shape)