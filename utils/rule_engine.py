def adjust_category(data, predicted_category):
    """
    Adjust ML predicted category using business rules
    """

    hunger = data["hunger"]
    energy = data["energy_level"]
    time = data["time_slot"]
    mood = data["mood"]

    if hunger >= 4 and time in ["evening", "night"]:
        return "heavy"

    if mood == "tired" and time == "morning":
        return "light"

    if hunger <= 2:
        return "snack"

    if energy <= 2:
        return "light"

    return predicted_category
