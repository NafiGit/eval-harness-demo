import unittest

import demo


class TestDemo(unittest.TestCase):
    def test_tally(self):
        self.assertEqual(demo.evaluate(demo.CASES, demo.mock_model),
                         {"correct": 3, "wrong": 1, "parse_failure": 1})

    def test_parse(self):
        self.assertEqual(demo.parse("Answer: -5"), -5)
        self.assertIsNone(demo.parse("forty-two"))
        self.assertIsNone(demo.parse("Answer: 4.5"))


if __name__ == "__main__":
    unittest.main()
