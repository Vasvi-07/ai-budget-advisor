def analyze_budget(income, rent, food, travel, other):
    total_expense = rent + food + travel + other
    savings = income - total_expense

    advice = ""

    if savings < 0:
        advice = "⚠️ You are overspending. Reduce non-essential expenses."
    elif savings < income * 0.2:
        advice = "Try saving at least 20% of your income."
    else:
        advice = "Great! Your budgeting looks healthy."

    report = f"""
    Income: ₹{income}
    Total Expenses: ₹{total_expense}
    Savings: ₹{savings}

    Advice: {advice}
    """

    return report