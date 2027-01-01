inputs = [1.1, 2.2, 3.3]

weight = [[2, 0, 0],
          [2, 2, 0],
          [2, 2, 2]]

biases = [0, 0, 1]

layer_outputs = []

for neuron_weight, neuron_bias in zip (weight, biases):
    neuron_output = 0
    for neuron_input, weight in zip (inputs, neuron_weight):
        neuron_output += neuron_input*weight
    neuron_output += neuron_bias
    layer_outputs.append(neuron_output)
print(layer_outputs)
    