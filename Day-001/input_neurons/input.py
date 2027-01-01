'''
NEURON WITH 3 INPUTS
'''

inputs = [1, 2, 3]
weight = [0.2, 0.8, -0.5]
bias = 2

outputs = (inputs [0] * weight[0] + inputs [1] * weight [1] + inputs [2] * weight [2] + bias)

print(outputs)


'''
NEURONS WITH 4 INPUTS
'''

inputs2 = [1.0, 2.0, 3.0, 2.5]
weight2 = [0.2, 0.8, -0.5, 1.0]
bias2 = 2.0

outputs2 = (inputs2 [0] * weight2 [0] + inputs2 [1] * weight2 [1] + inputs2 [2] * weight2 [2] + inputs2 [3] * weight2 [3] + bias)

print(outputs2)