import unittest
from operator_app.goals import parse_goal, parse_partial


class BudgetGrammarTests(unittest.TestCase):
    def test_valid_budgets_preserve_exact_cents(self):
        for text, cents in [("900", 90000), ("1,234.56", 123456),
                            ("1234.56", 123456), ("0.01", 1),
                            ("100,000.00", 10000000)]:
            for parse in (parse_goal, parse_partial):
                with self.subTest(text=text, parser=parse.__name__):
                    self.assertEqual(parse(f"Buy 2 mice within ${text}")["budget_cents"], cents)

    def test_malformed_grouping_is_never_reinterpreted(self):
        for text in ("9,0", "1,,000", ",900", "900,", "12,34.56",
                     "1,00,000", "1,2345", "1.234", "-10", "1e3", "NaN"):
            for parse in (parse_goal, parse_partial):
                with self.subTest(text=text, parser=parse.__name__):
                    with self.assertRaises(ValueError):
                        parse(f"Buy 2 mice within ${text}")

    def test_partial_goal_without_budget_still_requests_clarification(self):
        self.assertEqual(parse_partial("Restock keyboards"), {"sku": "KEYBOARD"})


if __name__ == "__main__":
    unittest.main()
