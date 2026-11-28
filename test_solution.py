import unittest
from types import SimpleNamespace
from unittest.mock import patch

from openai import APIStatusError

from api_demo import CampaignRequestError, OPENROUTER_URL, request_campaign
from solution import solve


class TestSolve(unittest.TestCase):
    def test_s01_valid_inputs(self):
        prompt = solve("Trail shoes", "Weekend hikers", 1200)
        self.assertIsInstance(prompt, str)
        self.assertIn("Create a practical 30-day marketing campaign", prompt)
        self.assertIn("List exactly five distinct strategies", prompt)

    def test_s02_different_products_and_audiences(self):
        cases = [("Meal kits", "Busy parents"), ("Language app", "College students")]
        for product, audience in cases:
            with self.subTest(product=product, audience=audience):
                prompt = solve(product, audience, 300)
                self.assertIn(f"Product: {product}", prompt.splitlines())
                self.assertIn(f"Target audience: {audience}", prompt.splitlines())

    def test_s03_empty_product(self):
        for product in ("", "   "):
            with self.subTest(product=product):
                with self.assertRaisesRegex(ValueError, "Product and target audience are required"):
                    solve(product, "Weekend hikers", 1200)

    def test_s04_empty_target_audience(self):
        for audience in ("", "   "):
            with self.subTest(audience=audience):
                with self.assertRaisesRegex(ValueError, "Product and target audience are required"):
                    solve("Trail shoes", audience, 1200)

    def test_s05_zero_budget(self):
        with self.assertRaisesRegex(ValueError, "Budget must be a positive finite number"):
            solve("Trail shoes", "Weekend hikers", 0)

    def test_s06_negative_budget(self):
        with self.assertRaisesRegex(ValueError, "Budget must be a positive finite number"):
            solve("Trail shoes", "Weekend hikers", -50)

    def test_s07_invalid_or_non_finite_budget(self):
        for budget in ("abc", "", None, True, "NaN", float("inf"), float("-inf")):
            with self.subTest(budget=budget):
                with self.assertRaisesRegex(ValueError, "Budget must be a positive finite number"):
                    solve("Trail shoes", "Weekend hikers", budget)

    def test_s08_prompt_contains_exact_business_inputs_and_budget_cap(self):
        prompt = solve(" Trail shoes ", " Weekend hikers ", "1200.50")
        self.assertIn("Product: Trail shoes", prompt.splitlines())
        self.assertIn("Target audience: Weekend hikers", prompt.splitlines())
        self.assertIn("Maximum campaign budget: 1200.50", prompt.splitlines())
        self.assertIn("allocations must be at most 1200.50.", prompt)


class TestOpenRouterIntegration(unittest.TestCase):
    config = ("mock-key", OPENROUTER_URL, "openai/gpt-4o-mini")

    @patch("api_demo.OpenAI")
    def test_a01_sends_prompt_and_returns_content_and_usage(self, mock_sdk):
        prompt = solve("Trail shoes", "Weekend hikers", 1200)
        create = mock_sdk.return_value.__enter__.return_value.chat.completions.create
        usage = SimpleNamespace(prompt_tokens=10, completion_tokens=20, total_tokens=30)
        create.return_value = SimpleNamespace(
            choices=[SimpleNamespace(message=SimpleNamespace(content="Sample campaign"))],
            usage=usage,
        )

        content, returned_usage = request_campaign(prompt, self.config)

        self.assertEqual(content, "Sample campaign")
        self.assertEqual(returned_usage.total_tokens, 30)
        self.assertEqual(mock_sdk.call_args.kwargs["base_url"], OPENROUTER_URL)
        create.assert_called_once()
        payload = create.call_args.kwargs
        self.assertEqual(payload["model"], "openai/gpt-4o-mini")
        self.assertEqual([message["role"] for message in payload["messages"]], ["system", "user"])
        self.assertIn("experienced marketing strategist", payload["messages"][0]["content"])
        self.assertEqual(payload["messages"][1]["content"], prompt)

    @patch("api_demo.OpenAI")
    def test_a02_handles_http_errors_without_echoing_credentials(self, mock_sdk):
        create = mock_sdk.return_value.__enter__.return_value.chat.completions.create
        cases = [(401, "Authentication failed"), (402, "Payment required"), (429, "Rate limit")]
        for status, expected_message in cases:
            with self.subTest(status=status):
                response = SimpleNamespace(status_code=status, request=None, headers={})
                create.side_effect = APIStatusError("mock-key", response=response, body=None)

                with self.assertRaisesRegex(CampaignRequestError, expected_message) as result:
                    request_campaign("Campaign prompt", self.config)
                self.assertNotIn("mock-key", str(result.exception))


if __name__ == "__main__":
    unittest.main()
