
"""
DAY 001: THREE-NEURON LAYER

TOPIC:
- Neuron calculations
- Inputs, weights, and biases
- Nested for loops
- zip()

PROBLEM:
You are building a simple neural network layer
containing 3 neurons.

Each neuron receives 3 inputs. Every neuron has
its own weights and bias.

Your task is to calculate the output of each neuron.

GIVEN DATA:
"""

inputs = [2, 3, 4]

weights = [
    [0.5, 0.2, 0.8],
    [0.1, 0.4, 0.6],
    [0.3, 0.7, 0.9]
]

biases = [1, 2, 3]

"""
INSTRUCTIONS:

1. Create an empty list named layer_outputs.
2. Use zip() to iterate through weights and biases.
3. Calculate the weighted sum of each neuron.
4. Add the corresponding bias.
5. Store each neuron output in layer_outputs.
6. Print the final outputs.

EXPECTED OUTPUT FORMAT:
[output1, output2, output3]

CHALLENGE:
Solve this using nested for loops.
Do not use NumPy.
Do not manually calculate each neuron.
"""
