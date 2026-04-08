# Debt Calculator / Credit Card Optimization Tool

## Overview
This application helps users evaluate different strategies for paying off credit card debt using a lump sum of money. 
It allows users to input multiple credit cards and analyzes various payoff combinations to determine the most effective approach.

The goal is to help users reduce interest, improve monthly cash flow, and make informed debt repayment decisions.

---

## Features

- Input multiple credit cards manually
- Specify:
  - Balance
  - APR (interest rate)
  - Minimum payment
- Enter a lump sum amount to allocate toward debt
- Automatically evaluates all possible payoff combinations
- Estimates:
  - Remaining debt
  - Freed monthly payment
  - Net monthly impact
  - Estimated payoff time
- Ranks scenarios based on overall financial benefit

---

## How It Works

1. User enters the number of credit cards
2. For each card, the user inputs:
   - Name
   - Balance
   - APR
   - Minimum payment
3. User enters a lump sum amount
4. The program:
   - Generates all possible combinations of cards to pay off
   - Filters out scenarios that exceed the lump sum
   - Simulates payoff timelines using an avalanche strategy
   - Scores and ranks each scenario
5. Displays the top recommended scenarios

---

## How to Run

1. Ensure you have Python installed (Python 3.x recommended)

2. Run the program:

```bash
python debt_calculator.py
