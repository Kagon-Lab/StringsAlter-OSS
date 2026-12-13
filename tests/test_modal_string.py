import math
import tempfile
import unittest
import wave
from pathlib import Path
from src.modal_string import render, write_wav


class ModalTests(unittest.TestCase):
    def test_length(self):
        self.assertEqual(len(render(seconds=.01, sample_rate=8000)), 80)

    def test_determinism(self):
        self.assertEqual(render(seconds=.02), render(seconds=.02))

    def test_finite(self):
        self.assertTrue(all(math.isfinite(x) for x in render(seconds=.02)))

    def test_silent_gain(self):
        self.assertTrue(all(x == 0 for x in render(seconds=.02, gain=0)))

    def test_single_mode(self):
        args = dict(frequency=100, sample_rate=8000, seconds=.02, modes=1,
                    pluck=.5, observe=.5, stiffness=.3, loss=2, high_loss=0, gain=.5)
        for i, x in enumerate(render(**args)):
            t = i / 8000
            self.assertAlmostEqual(x, .5*math.exp(-2*t)*math.cos(2*math.pi*100*t), places=12)

    def test_nyquist_guard(self):
        a = dict(frequency=3000, sample_rate=8000, seconds=.02)
        self.assertEqual(render(**a, modes=1), render(**a, modes=256))

    def test_bad_params(self):
        for kwargs in ({'frequency': float('nan')}, {'pluck': 0}, {'modes': 0},
                       {'sample_rate': 1}, {'seconds': 0}, {'loss': -1}):
            with self.subTest(kwargs=kwargs), self.assertRaises(ValueError):
                render(**kwargs)

    def test_wav(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / 'test.wav'
            write_wav(p, render(seconds=.01, sample_rate=8000), 8000)
            with wave.open(str(p), 'rb') as w:
                self.assertEqual((w.getnchannels(), w.getsampwidth(), w.getframerate(), w.getnframes()), (1, 2, 8000, 80))
