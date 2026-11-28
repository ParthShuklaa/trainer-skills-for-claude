from decimal import Decimal, InvalidOperation


def solve(product, audience, budget):
    product = product.strip()
    audience = audience.strip()
    if not product or not audience:
        raise ValueError("Product and target audience are required.")

    budget_error = "Budget must be a positive finite number."
    try:
        amount = Decimal(str(budget).strip())
    except InvalidOperation:
        raise ValueError(budget_error) from None

    if not amount.is_finite() or amount <= 0:
        raise ValueError(budget_error)

    return (
        "Role\n"
        "Act as an experienced marketing strategist.\n\n"
        "Context\n"
        f"Product: {product}\n"
        f"Target audience: {audience}\n"
        f"Maximum campaign budget: {amount}\n\n"
        "Task\n"
        "Create a practical 30-day marketing campaign for this product and audience.\n\n"
        "Instructions\n"
        "- Base the plan on the supplied information and label any assumptions.\n"
        "- For each strategy, provide a channel, a key message, and a concrete action.\n"
        "- Tie the timeline and KPIs to the proposed strategies and channels.\n\n"
        "Constraints\n"
        f"- The sum of all channel allocations must be at most {amount}. "
        "Count each planned expense once, verify the sum, and reduce allocations "
        "if necessary before presenting the plan.\n"
        "- Do not fabricate market statistics or present estimates as verified facts. "
        "Omit unverified statistics and label proposed KPI targets as targets.\n\n"
        "Output format\n"
        "1. Customer profile: Describe likely needs, motivations, and barriers.\n"
        "2. Marketing strategies: List exactly five distinct strategies.\n"
        "3. Channel-wise budget allocation: Show a table with channel, amount, "
        "and rationale. Include the total and the remaining budget.\n"
        "4. 30-day execution timeline: List actions and milestones for days 1-7, "
        "8-14, 15-21, and 22-30.\n"
        "5. KPIs: List each metric, its proposed target, and how to measure it.\n"
        "6. Risks and assumptions: List key assumptions, risks, and mitigations."
    )


if __name__ == "__main__":
    product = input("Product name: ")
    audience = input("Target audience: ")
    budget = input("Marketing budget: ")

    try:
        print(solve(product, audience, budget))
    except ValueError as error:
        print(f"Error: {error}")
