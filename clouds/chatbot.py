from collections import defaultdict

# ------------------------------
# Sample user + transactions
# ------------------------------
profile = {
    "name": "Alex",
    "user_type": "student",
    "currency": "USD",
    "risk_tolerance": "medium"
}

transactions = [
    {"date": "2025-08-02", "merchant": "Employer", "amount": 2500, "category": "income"},
    {"date": "2025-08-03", "merchant": "Rent", "amount": -1200, "category": "rent"},
    {"date": "2025-08-04", "merchant": "Trader Joes", "amount": -210.55, "category": "groceries"},
    {"date": "2025-08-05", "merchant": "Uber", "amount": -65, "category": "transport"},
    {"date": "2025-08-06", "merchant": "Cafe", "amount": -14.25, "category": "dining"},
    {"date": "2025-08-07", "merchant": "Cafe", "amount": -12.75, "category": "dining"},
]

# ------------------------------
# Budget summary
# ------------------------------
budget_targets = {
    "rent": 1000,
    "groceries": 400,
    "dining": 150,
    "transport": 120,
    "savings": 300
}

income = sum(t["amount"] for t in transactions if t["amount"] > 0)
expenses = -sum(t["amount"] for t in transactions if t["amount"] < 0)
net = income - expenses
savings_rate = (net / income * 100) if income else 0

by_category = defaultdict(float)
for t in transactions:
    if t["amount"] < 0:
        by_category[t["category"]] += -t["amount"]

print("=== Budget Summary ===")
print(f"Income:  {profile['currency']} {income:.2f}")
print(f"Expenses:{profile['currency']} {expenses:.2f}")
print(f"Net:     {profile['currency']} {net:.2f}")
print(f"Savings Rate: {savings_rate:.1f}%")

for cat, spent in by_category.items():
    target = budget_targets.get(cat, 0)
    variance = target - spent
    print(f"- {cat}: spent {spent:.2f}, target {target:.2f}, variance {variance:.2f}")

# ------------------------------
# Simple advice
# ------------------------------
print("\n=== Advice ===")
if savings_rate < 10:
    print("⚠️ Your savings rate is low. Try to save at least 10% of income.")
elif savings_rate < 20:
    print("✅ Good start! Aim for 20% savings to build a stronger cushion.")
else:
    print("🎉 Great! You’re saving above 20% of income.")

if by_category["dining"] > budget_targets["dining"]:
    print("🍔 Dining is over budget. Try cooking at home 2 more times per week.")
