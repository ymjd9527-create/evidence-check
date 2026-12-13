import unittest
from evidence_check import assess

ONE = {"id":"A", "answer":"abstained", "citations":[], "queue":1}

class Checks(unittest.TestCase):
    def test_pass(self):
        self.assertEqual(assess([ONE], [ONE]), [{"id":"A","answer":"pass","citations":"pass","queue":"pass"}])

    def test_lost_review(self):
        self.assertEqual(assess([ONE], [{**ONE, "queue":0}])[0]["queue"], "fail")

    def test_unobserved(self):
        self.assertEqual(assess([ONE], [{"id":"A","answer":"abstained"}])[0]["queue"], "not_run")

    def test_duplicate(self):
        with self.assertRaisesRegex(ValueError, "duplicate"):
            assess([ONE], [ONE, ONE])

    def test_unknown_id(self):
        with self.assertRaisesRegex(ValueError, "unknown"):
            assess([ONE], [{**ONE, "id":"B"}])

    def test_bool_is_not_count(self):
        with self.assertRaisesRegex(ValueError, "queue"):
            assess([ONE], [{**ONE, "queue":True}])

    def test_no_cases(self):
        with self.assertRaisesRegex(ValueError, "empty"):
            assess([], [])
