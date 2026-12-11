"""CPU unit tests for the scoring contract. These do not validate GPU inference."""
import unittest
from demo.inference_reference import validate_input, scores_from_logits


class ReferenceTests(unittest.TestCase):
    def test_logit_order_and_stability(self):
        scores = scores_from_logits([10000, 10001, 10000])
        self.assertEqual(max(scores,key=scores.get), 'Refutes')
        self.assertAlmostEqual(sum(scores.values()), 1)
        self.assertEqual(scores, scores_from_logits([0, 1, 0]))

    def test_invalid_scores(self):
        for x in [[1, 2], [float('nan'), 0, 1], [float('inf'), 0, 1]]:
            with self.assertRaises(ValueError):
                scores_from_logits(x)

    def test_input_validation(self):
        for claim,evidence in [('', 'abc'), ('a','  '), (None, 'a'), ('a'*4001,'b'), ('a','b'*60001)]:
            with self.assertRaises(ValueError):
                validate_input(claim,evidence)
        validate_input('Phát biểu', 'Bằng chứng')


if __name__ == '__main__':
    unittest.main()
