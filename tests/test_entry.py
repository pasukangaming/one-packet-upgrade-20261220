import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from main import MAX_CHARACTERS, SENTENCE, validate


class EntryTest(unittest.TestCase):
    def test_sentence_fits_gate(self):
        self.assertGreaterEqual(len(SENTENCE), 1)
        self.assertLessEqual(len(SENTENCE), MAX_CHARACTERS)
        self.assertTrue(SENTENCE.strip())
        self.assertEqual(validate(SENTENCE), SENTENCE)

    def test_single_sentence(self):
        self.assertEqual(SENTENCE.count("."), 1)
        self.assertTrue(SENTENCE.endswith("."))

    def test_names_the_upgrade(self):
        lowered = SENTENCE.lower()
        self.assertIn("egg yolk", lowered)
        self.assertIn("noodle", lowered)


if __name__ == "__main__":
    unittest.main()
