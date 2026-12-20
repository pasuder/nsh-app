__author__ = 'paoolo'

import math


def euclidean(obj1, obj2):
    r"""
    Euclidean measure, used in competitive learning mode.

    d(x, w_i) = \sqrt(\sum_{j=1}^{N} (x_j - w_{ij})^2) )
    """
    return math.sqrt(math.fsum([math.pow(obj[0] - obj[1], 2.0) for obj in zip(obj1, obj2)]))


def scalar(obj1, obj2):
    r"""
    Scalar measure, used in competitive learning mode.

    d(x, w_i) = \sum_{j=1}^{N} (x_j * w_{ij})
    """
    return math.fsum([obj[0] * obj[1] for obj in zip(obj1, obj2)])


def manhattan(obj1, obj2):
    r"""
    Manhattan measure, under L_1 standard, used in competitive learning mode.

    d(x, w_i) = \sqrt(\sum_{j=1}^{N} abs(x_j - w_{ij}) )
    """
    return math.sqrt(math.fsum([math.fabs(obj[0] - obj[1]) for obj in zip(obj1, obj2)]))


def manhattan_infinity(obj1, obj2):
    r"""
    Manhattan measure, under L_infinity standard, used in competitive learning mode.

    d(x, w_i) = \max_{j} (x_j - w_{ij})
    """
    return max([obj[0] - obj[1] for obj in zip(obj1, obj2)])
