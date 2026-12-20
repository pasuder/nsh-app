__author__ = 'paoolo'

import random

from nsh_app.function.trainer import instar, neighborhood
from nsh_app.tools.function import normalize


def train_competitive(network, signals, iterations, learning_rate):
    trainer = instar(learning_rate)
    signals = [normalize(signal) for signal in signals]

    for iteration in range(iterations):
        random.shuffle(signals)
        for signal in signals:
            winner = network[0].get_winners(signal)[0]
            trainer(winner, signal, iteration)


def train_neighborhood(network, signals, iterations, learning_rate, measurement, neighborhood_radius):
    trainer = neighborhood(learning_rate, measurement, neighborhood_radius)
    signals = [normalize(signal) for signal in signals]

    for iteration in range(iterations):
        random.shuffle(signals)
        for signal in signals:
            winner = network[0].get_winners(signal)[0]
            for neuron in network[0]:
                trainer(neuron, winner, signal, iteration)
