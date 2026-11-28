import os
from pathlib import Path

from dotenv import load_dotenv
from openai import APIConnectionError, APIStatusError, APITimeoutError, OpenAI

from solution import solve

OPENROUTER_URL = "https://openrouter.ai/api/v1"


class CampaignRequestError(Exception):
    """An error message safe to display to the user."""


def load_openrouter_config():
    load_dotenv(Path(__file__).resolve().with_name(".env"))
    api_key = os.getenv("OPENAI_API_KEY", "").strip()
    base_url = os.getenv("OPENAI_BASE_URL", "").strip().rstrip("/")
    model = os.getenv("OPENAI_MODEL", "").strip()

    if not api_key or api_key == "YOUR_ASSIGNED_API_KEY":
        raise CampaignRequestError("Set OPENAI_API_KEY in your local .env file.")
    if base_url != OPENROUTER_URL:
        raise CampaignRequestError(f"Set OPENAI_BASE_URL to {OPENROUTER_URL}.")
    if not model:
        raise CampaignRequestError("Set OPENAI_MODEL in your local .env file.")
    return api_key, base_url, model


def request_campaign(prompt, config):
    api_key, base_url, model = config

    try:
        with OpenAI(
            api_key=api_key, base_url=base_url, timeout=30.0, max_retries=0
        ) as client:
            response = client.chat.completions.create(
                model=model,
                messages=[
                    {
                        "role": "system",
                        "content": (
                            "You are an experienced marketing strategist. "
                            "Label assumptions and omit unverified market statistics."
                        ),
                    },
                    {"role": "user", "content": prompt},
                ],
            )
    except APITimeoutError:
        raise CampaignRequestError(
            "The request timed out. Wait briefly before trying again."
        ) from None
    except APIConnectionError:
        raise CampaignRequestError(
            "Could not connect to OpenRouter. Check your network or proxy."
        ) from None
    except APIStatusError as error:
        messages_by_status = {
            401: "Authentication failed. Check that your OpenRouter key is valid.",
            402: "Payment required. Check your OpenRouter credits and key spending limit.",
            429: "Rate limit reached. Wait before trying again.",
        }
        message = messages_by_status.get(
            error.status_code, f"OpenRouter returned HTTP {error.status_code}."
        )
        raise CampaignRequestError(message) from None

    content = response.choices[0].message.content if response.choices else None
    return content, response.usage


def main():
    try:
        config = load_openrouter_config()
        product = input("Product name: ")
        audience = input("Target audience: ")
        budget = input("Marketing budget: ")
        prompt = solve(product, audience, budget)
        content, usage = request_campaign(prompt, config)
    except (ValueError, CampaignRequestError) as error:
        print(f"Error: {error}")
        return 1
    if content and content.strip():
        print("\nGenerated campaign")
        print(content)
    else:
        print("OpenRouter returned no campaign text.")

    if usage is not None:
        print(f"Token usage: {usage.prompt_tokens} input, "
              f"{usage.completion_tokens} output, {usage.total_tokens} total.")
    else:
        print("Token usage was not provided.")

    return 0 if content and content.strip() else 1


if __name__ == "__main__":
    raise SystemExit(main())
