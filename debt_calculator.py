"""
Debt Calculator / Credit Card Optimization Tool

This application allows users to input multiple credit card accounts, including
balance, APR (interest rate), and minimum payment. The program evaluates different
combinations of credit cards that could be paid off using a user-defined lump sum
of money.

For each scenario, the program:
- Determines which cards are paid off with the lump sum
- Calculates remaining debt and freed-up monthly payments
- Estimates payoff time for remaining balances using an avalanche-style repayment strategy
- Evaluates and ranks scenarios based on financial impact

The goal is to help users make informed decisions about how to allocate a lump sum
payment to minimize debt, reduce interest, and improve overall monthly cash flow.
"""

import itertools


class CreditCard:
    def __init__(self, name, balance, apr, min_payment):
        self.name = name
        self.balance = float(balance)
        self.apr = float(apr)
        self.min_payment = float(min_payment)

    def __repr__(self):
        return f"{self.name} (Balance: {self.balance}, APR: {self.apr}%, Min: {self.min_payment})"


def get_user_cards():
    cards = []

    num_cards = int(input("How many credit cards do you want to enter? "))

    for i in range(num_cards):
        print(f"\nCard {i + 1}")

        name = input("Name: ")
        balance = float(input("Balance: "))
        apr = float(input("APR (%): "))
        min_payment = float(input("Minimum Payment: "))

        card = CreditCard(name, balance, apr, min_payment)
        cards.append(card)

    return cards


def total_balance(cards):
    return sum(card.balance for card in cards)


def total_min_payments(cards):
    return sum(card.min_payment for card in cards)


def freed_cash_flow(cards, paid_off_cards):
    freed = 0
    for card in paid_off_cards:
        freed += card.min_payment
    return freed


def evaluate_scenario(cards, paid_off_subset, lump_sum, loan_payment):
    paid_off_names = [card.name for card in paid_off_subset]

    used = total_balance(paid_off_subset)

    if used > lump_sum:
        return None

    remaining_cards = [card for card in cards if card not in paid_off_subset]

    total_min_all = total_min_payments(cards)
    adjusted_budget = max(0, total_min_all - loan_payment)

    payoff_months = estimate_payoff_time(remaining_cards, adjusted_budget)

    freed_payment = freed_cash_flow(cards, paid_off_subset)
    remaining_debt = total_balance(remaining_cards)

    if remaining_cards:
        total_weight = sum(card.balance for card in remaining_cards)
        weighted_apr = sum(card.balance * card.apr for card in remaining_cards) / total_weight
    else:
        weighted_apr = 0

    net_monthly = freed_payment - loan_payment

    return {
        "payoff_months": payoff_months,
        "paid_off": paid_off_names,
        "used": used,
        "remaining_lump_sum": lump_sum - used,
        "freed_payment": freed_payment,
        "remaining_debt": remaining_debt,
        "avg_apr": weighted_apr,
        "net_monthly": net_monthly
    }


def generate_scenarios(cards, lump_sum, loan_payment):
    results = []

    for r in range(len(cards) + 1):
        for subset in itertools.combinations(cards, r):
            result = evaluate_scenario(cards, subset, lump_sum, loan_payment)
            if result:
                results.append(result)

    return results


def estimate_payoff_time(remaining_cards, monthly_budget):
    if monthly_budget <= 0:
        return float('inf')

    cards = [CreditCard(c.name, c.balance, c.apr, c.min_payment) for c in remaining_cards]
    months = 0

    while any(c.balance > 0 for c in cards):
        if months > 1000:
            return float('inf')

        months += 1

        # Apply interest
        for c in cards:
            if c.balance > 0:
                monthly_rate = c.apr / 100 / 12
                c.balance += c.balance * monthly_rate

        # Sort by highest APR (avalanche)
        cards.sort(key=lambda x: x.apr, reverse=True)

        remaining_budget = monthly_budget

        for c in cards:
            if c.balance <= 0:
                continue

            payment = min(c.balance, remaining_budget)
            c.balance -= payment
            remaining_budget -= payment

            if remaining_budget <= 0:
                break

    return months


def score_scenario(scenario):
    freed_weight = scenario['freed_payment'] * 2
    debt_penalty = scenario['remaining_debt'] * 0.001
    apr_penalty = scenario['avg_apr']

    return freed_weight - debt_penalty - apr_penalty


def main():
    cards = get_user_cards()

    lump_sum = float(input("\nEnter lump sum amount: "))

    # Fixed consolidation loan payment
    loan_payment = 828.21

    total_min_all = total_min_payments(cards)

    scenarios = generate_scenarios(cards, lump_sum, loan_payment)

    scored = []
    for s in scenarios:
        s['score'] = score_scenario(s)
        scored.append(s)

    ranked = sorted(scored, key=lambda x: x['score'], reverse=True)

    print("\n=== TOP SCENARIOS ===\n")

    for i, s in enumerate(ranked[:10], start=1):
        print(f"Scenario {i}")
        print(f"Pay off: {s['paid_off']}")
        print(f"Total Monthly Min (All Cards): ${total_min_all:.2f}")
        print(f"Loan Payment: ${loan_payment:.2f}")

        new_total = total_min_all - s['freed_payment']
        print(f"New Monthly Min After Payoff: ${new_total:.2f}")

        print(f"Remaining Lump Sum: ${s['remaining_lump_sum']:.2f}")
        print(f"Freed Monthly Payment: ${s['freed_payment']:.2f}")
        print(f"Net Monthly Impact: ${s['net_monthly']:.2f}")
        print(f"Remaining Debt: ${s['remaining_debt']:.2f}")
        print(f"Avg APR: {s['avg_apr']:.2f}%")
        print(f"Score: {s['score']:.2f}")
        print(f"Estimated Payoff Time: {s['payoff_months']} months")
        print("---------------------------")


if __name__ == "__main__":
    main()