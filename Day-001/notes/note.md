# Day 001 - Neuron Calculations

## Topics Learned
- Inputs
- Weights
- Biases
- Nested for loops
- zip()

## What I Understood

A neuron receives inputs and multiplies each
input by its corresponding weight.

After calculating the weighted sum, it adds
the neuron's bias to produce an output.

## Important Concepts

### zip()
The zip() function pairs corresponding elements
from two or more iterables.

Example:

```python
inputs = [2, 3, 4]
weights = [0.5, 0.2, 0.8]

for input_value, weight in zip(inputs, weights):
    print(input_value, weight)
```

### Bias
A bias is an additional value added to the
weighted sum of a neuron.

## What I Found Difficult
- Understanding how nested loops work.
- Understanding how zip() pairs inputs and weights.

## Key Takeaway

I learned how to calculate the outputs of
multiple neurons using Python loops.
