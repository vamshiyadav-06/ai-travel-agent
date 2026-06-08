def calculate_budget(
    total_budget,
    days
):

    daily_budget = total_budget / days

    return {
        "total_budget": total_budget,
        "days": days,
        "daily_budget": round(daily_budget, 2)
    }