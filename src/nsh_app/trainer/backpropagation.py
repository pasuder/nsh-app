import random

from nsh_app.tools.function import normalize

__author__ = 'paoolo'

from nsh_app.function.trainer import backward, backward_momentum


def train_backward(network, signals, targets, iterations, learning_rate):
    trainer = backward(learning_rate)
    signals = [normalize(signal) for signal in signals]
    signals_and_targets = list(zip(signals, targets))

    for iteration in range(iterations):
        random.shuffle(signals_and_targets)
        for signal, target in signals_and_targets:
            trainer(network, target, iteration, signal)


def train_backward_momentum(network, signals, targets, iterations, learning_rate, momentum_rate):
    trainer = backward_momentum(learning_rate, momentum_rate)
    signals = [normalize(signal) for signal in signals]
    signals_and_targets = list(zip(signals, targets))

    for iteration in range(iterations):
        random.shuffle(signals_and_targets)
        for signal, target in signals_and_targets:
            trainer(network, target, iteration, signal)
