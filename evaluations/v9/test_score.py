import unittest

from score import AXES, cases, read, score


class Scores(unittest.TestCase):
    def setUp(self):
        self.tasks = cases()
        self.rows = read('results.json')

    def test_missing_payment(self):
        with self.assertRaises(ValueError):
            score(self.tasks, self.rows[:-1])

    def test_invalid_grade(self):
        self.rows[0]['pass']['A'] = 'false'
        with self.assertRaises(ValueError):
            score(self.tasks, self.rows)

    def test_separate_results(self):
        for row in self.rows:
            row['pass'][row['mojo']] = True
        for index in (0, 1, -1):
            row = self.rows[index]
            row['pass'][row['mojo']] = False
        counts = score(self.tasks, self.rows)['mojo']
        self.assertEqual(sum(counts[k] for k in AXES), 8)
        self.assertEqual(counts['payment'], 4)
