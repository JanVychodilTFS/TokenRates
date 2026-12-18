import unittest

from parse_credit_rates import parse_credit_rates


class ParseCreditRatesTests(unittest.TestCase):
    def test_reads_rates_from_original_and_expanded_tables(self):
        tables = {
            "original": (
                "| Model | Input tokens | Cached input tokens | Output tokens |\n"
                "| --- | --- | --- | --- |\n"
                "| GPT Test | 50 credits | 2.5 credits | 1,250 credits |"
            ),
            "available in": (
                "| **Model** | **Available in** | **Input tokens (credits per 1M)**"
                " | **Cached input tokens (credits per 1M)**"
                " | **Output tokens (credits per 1M)** |\n"
                "| --- | --- | --- | --- | --- |\n"
                "| GPT Test | Work, Codex | 50 credits | 2.5 credits | 1,250 credits |"
            ),
            "reordered": (
                "| Model | Output tokens | Available in | Input tokens | Cached input tokens |\n"
                "| --- | --- | --- | --- | --- |\n"
                "| GPT Test | 1,250 credits | Work | 50 credits | 2.5 credits |"
            ),
        }
        expected = [
            {
                "model": "GPT Test",
                "input_credits_per_mtok": 50,
                "cached_input_credits_per_mtok": 2.5,
                "output_credits_per_mtok": 1250,
            }
        ]
        for layout, table in tables.items():
            with self.subTest(layout=layout):
                self.assertEqual(parse_credit_rates(table), expected)
