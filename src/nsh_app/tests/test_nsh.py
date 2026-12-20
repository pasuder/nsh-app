import contextlib
import io
import math
import os
import random
import subprocess
import sys
import unittest

from nsh_app.function import activation, measures
from nsh_app.sh import interpreter, parser
from nsh_app.tools.function import normalize

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
MAIN = os.path.join(ROOT, 'src', 'nsh_app', 'main.py')
EXAMPLES = os.path.join(ROOT, 'examples')


def run_script(text):
    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        for line in text.strip().splitlines():
            interpreter.interpret(line)
    return out.getvalue()


class FunctionTest(unittest.TestCase):
    def test_measures(self):
        self.assertEqual(measures.euclidean([0, 0], [3, 4]), 5.0)
        self.assertEqual(measures.scalar([1, 2], [3, 4]), 11.0)
        self.assertEqual(measures.manhattan_infinity([1, 5], [0, 2]), 3)

    def test_activation(self):
        self.assertEqual(activation.threshold_unipolar()(-0.1), 0.0)
        self.assertEqual(activation.threshold_unipolar()(0.1), 1.0)
        self.assertAlmostEqual(float(activation.sigmoid_unipolar(1.0)(0.0)), 0.5)
        self.assertEqual(activation.linear_cut()(5.0), 1.0)


class ParserTest(unittest.TestCase):
    def test_parse_values(self):
        self.assertEqual(parser.parse_floats('1.0,2.5'), [1.0, 2.5])
        self.assertEqual(parser.parse_ints('1,2'), [1, 2])
        self.assertEqual(parser.parse_signals('1,0;0,1'), [[1.0, 0.0], [0.0, 1.0]])

    def test_parse_function(self):
        func = parser.parse_activation_func('threshold_unipolar,0.5')
        self.assertEqual(func(0.4), 0.0)
        self.assertEqual(func(0.6), 1.0)

    def test_parse_config(self):
        rate, iterations = parser.parse_config_bp('const,0.7;10')
        self.assertEqual(rate(5), 0.7)
        self.assertEqual(iterations, 10)

    def test_unknown_function_returns_none(self):
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertIsNone(parser.parse_activation_func('nope'))


class InterpreterTest(unittest.TestCase):
    def test_echo(self):
        self.assertEqual(run_script('echo hello world'), 'hello world\n')

    def test_backpropagation_learns(self):
        random.seed(1)
        run_script('''
new_neuron N1 sigmoid_bipolar 0.0,0.0 0.0 0
new_neuron N2 sigmoid_bipolar 0.0,0.0 0.0 0
new_neuron N3 sigmoid_bipolar 0.0,0.0 0.0
new_layer L1 N1,N2
new_layer L2 N3
new_network Net L1,L2
init Net 0.0 1.0
''')
        net = interpreter.ENVIRONMENT['Net']
        signals = [normalize([0.123, 0.456]), normalize([0.321, 0.654])]

        def total_error():
            return sum(abs(float(net.compute(s)[0]) - t) for s, t in zip(signals, [0.2, 0.4]))

        before = total_error()
        run_script('train_bp Net const,0.7 1000 0.123,0.456;0.321,0.654 0.2;0.4')
        self.assertLess(total_error(), before)

    def test_kohonen_winner_is_stable_after_training(self):
        random.seed(1)
        run_script('''
new_kohonen K sigmoid_bipolar 4 2 2
init K 0.0 1.0
train_c K const,0.1 500 1.0,0.0,0.0,0.0;0.0,1.0,0.0,0.0;0.0,0.0,1.0,0.0;0.0,0.0,0.0,1.0
''')
        layer = interpreter.ENVIRONMENT['K'][0]
        winners = [tuple(layer.get_winners_indexes(normalize(s)))
                   for s in ([1.0, 0, 0, 0], [0, 1.0, 0, 0], [0, 0, 1.0, 0], [0, 0, 0, 1.0])]
        self.assertTrue(all(len(w) == 1 and 0 <= w[0] < 4 for w in winners))


class ExamplesTest(unittest.TestCase):
    def test_examples_run_without_errors(self):
        env = dict(os.environ, PYTHONPATH=os.path.join(ROOT, 'src'))
        for name in sorted(os.listdir(EXAMPLES)):
            with self.subTest(example=name):
                result = subprocess.run([sys.executable, MAIN, '-f', os.path.join(EXAMPLES, name)],
                                        env=env, capture_output=True, text=True, timeout=300)
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertNotIn('Traceback', result.stderr)
                self.assertNotIn('Internal error', result.stderr)


if __name__ == '__main__':
    unittest.main()
