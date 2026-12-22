from functools import reduce
__author__ = 'paoolo'


def compute_error_on_neuron(neuron, error):
    return [weight * error for weight in neuron.weights]


def compute_error_on_layer(layer, errors):
    # compute error on each neuron in layer and get sequence of sequence
    errors = [compute_error_on_neuron(val[0], val[1]) for val in zip(layer.neurons, errors)]
    if len(errors) > 0:
        # transpose matrix
        seq = [[] for _ in range(len(errors[0]))]
        for error in errors:
            for val in zip(seq, error):
                val[0].append(val[1])
        # return reduced vector of errors per neuron
        return [reduce(lambda acc, val: acc + val, e) for e in seq]


def compute_error_on_network(network, values, targets):
    values = network.compute(values)
    errors = [(val[0] - val[1]) for val in zip(targets, values)]

    all_errors = [errors]
    for layer in network.layers[::-1]:
        errors = compute_error_on_layer(layer, errors)
        all_errors.append(errors)

    return all_errors[::-1]
