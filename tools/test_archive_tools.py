"""Structural tests for the archive and evaluation tooling (branch 001)."""
import unittest

from evaluate_ocr import normalise


class NormaliseTests(unittest.TestCase):
    def test_lowercase_and_punctuation(self):
        self.assertEqual(normalise("Rutherford's Alpha-Particle!"), "rutherford s alpha particle")

    def test_whitespace_collapsed(self):
        self.assertEqual(normalise("a\r\n\tb   c"), "a b c")

    def test_unicode_subscripts_fold_to_digits(self):
        # NFKC folds the subscript 2 into an ordinary digit, so H₂O becomes h2o.
        self.assertEqual(normalise("H\u2082O"), "h2o")

    def test_empty(self):
        self.assertEqual(normalise("   \n"), "")


class ScoringTests(unittest.TestCase):
    def test_identical_text_scores_zero(self):
        import jiwer
        a = normalise("The ion of an element has 3 positive charges.")
        self.assertEqual(jiwer.cer(a, a), 0.0)
        self.assertEqual(jiwer.wer(a, a), 0.0)

    def test_one_wrong_word_is_measured(self):
        import jiwer
        ref = normalise("copper bromide calcium phosphate mercury chloride")
        hyp = normalise("copper bromide calcium phosphate mercury chlorate")
        self.assertGreater(jiwer.wer(ref, hyp), 0.0)
        self.assertLessEqual(jiwer.wer(ref, hyp), 0.25)


if __name__ == "__main__":
    unittest.main()
