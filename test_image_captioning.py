import unittest
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
import image_captioning as m
class T(unittest.TestCase):
    def test_red(self):
        self.assertIn("red", m.caption([(200, 10, 10), (180, 0, 0)]))
    def test_tie(self):
        self.assertIn("mixed", m.caption([(10, 10, 0)]))
    def test_empty(self):
        with self.assertRaises(ValueError):
            m.caption([])
