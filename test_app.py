import unittest
from backend import analyse, parse_vector
from verification import verify


def run(*texts, b=None):
    d = len(texts[0].split())
    return analyse([parse_vector(t, d) for t in texts], d, parse_vector(b, d) if b else None)


class Tests(unittest.TestCase):
    def test_required_cases(self):
        cases = [(("1 0", "0 1"), 2, True), (("1 2", "2 4"), 1, False),
                 (("1 0 0", "0 1 0", "0 0 1"), 3, True), (("1 0 0", "0 1 0"), 2, True),
                 (("1 2 3", "2 4 6", "3 6 9"), 1, False), (("0 0", "1 0"), 1, False),
                 (("1 0", "0 1", "1 1"), 2, False), (("0 0 0", "0 0 0"), 0, False)]
        for vectors, rank, independent in cases:
            r = run(*vectors)
            self.assertEqual((r["rank"], r["independent"]), (rank, independent), vectors)
            self.assertTrue(verify(r)[1], vectors)

    def test_systems(self):
        self.assertFalse(run("1 2", "2 4", b="1 1")["system"]["consistent"])
        self.assertEqual(run("1 0", "0 1", b="2 3")["system"]["solution"], [2, 3])

    def test_meaning(self):
        from backend import meaning
        self.assertIn("line", meaning(run("1 2", "2 4")))

    def test_invalid(self):
        for bad in ("a 1", "1", "1/0 2", "1_0 2", "1e3 1", "inf 1"):
            with self.assertRaises(ValueError):
                parse_vector(bad, 2)
        with self.assertRaises(ValueError):
            analyse([], 2)


if __name__ == "__main__":
    unittest.main()
