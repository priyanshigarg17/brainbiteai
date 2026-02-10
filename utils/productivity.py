def compute_productivity(user):

    score = 50

    if user["sleep_hours"] >= 7:
        score += 20

    if user["energy_level"] >= 4:
        score += 20

    if user["hunger"] <= 2:
        score += 10

    if user["next_task"] in ["coding","study"]:
        score += 10

    return min(100, score)
