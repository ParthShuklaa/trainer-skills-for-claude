import csv
import unittest
from pathlib import Path

from summarise_replies import summarise

SAMPLE = Path(__file__).parent.parent / "examples" / "sample-replies.csv"


class Tests(unittest.TestCase):
    def setUp(self):
        with open(SAMPLE, newline="", encoding="utf-8") as f:
            self.rows = list(csv.DictReader(f))

    def test_sample_numbers(self):
        s = summarise(self.rows)
        self.assertEqual((s["invited"], s["replied"], s["response_rate_percent"]), (10, 7, 70))
        self.assertEqual(s["used"], {"yes": 3, "partly": 2, "no": 2})
        self.assertEqual(s["using_percent_of_replies"], 71)
        self.assertEqual(s["hours_saved_per_week"], {"answered": 6, "median": 1.5, "min": 0, "max": 4})
        self.assertEqual(s["blockers"]["no licence"], 2)

    def test_only_permitted_quotes(self):
        quotes = summarise(self.rows)["quotes_allowed"]
        self.assertEqual(len(quotes), 2)
        self.assertNotIn("It gets me to a first version quickly.", quotes)

    def test_small_groups_have_no_role_breakdown(self):
        self.assertEqual(summarise(self.rows)["replies_by_role"], {"Backend developer": 3, "other roles": 4})
        self.assertNotIn("replies_by_role", summarise(self.rows[:4]))

    def test_no_replies(self):
        s = summarise([self.rows[5]])
        self.assertEqual(s["response_rate_percent"], 0)
        self.assertIsNone(s["using_percent_of_replies"])

    def test_bad_data_is_rejected(self):
        with self.assertRaises(ValueError):
            summarise(self.rows + [self.rows[0]])
        with self.assertRaises(ValueError):
            summarise([{**self.rows[0], "used": "maybe"}])
        with self.assertRaises(ValueError):
            summarise([{**self.rows[0], "hours_saved_per_week": "400"}])


if __name__ == "__main__":
    unittest.main()
