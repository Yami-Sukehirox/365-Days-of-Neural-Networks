inputs = [2, 3, 4]

weights = [[0.5, 0.2, 0.8],
           [0.1, 0.4, 0.6],
           [0.3, 0.7, 0.9]
           ]

biases = [1, 2, 3]

layer_outputs = []

for n_weight, n_bias in zip (weights, biases):
    neuron_outputs = 0
    for n_input, weights in zip (inputs, n_weight):
        neuron_outputs += n_input * weights
    neuron_outputs += n_bias
    layer_outputs.append(neuron_outputs)
print(layer_outputs)