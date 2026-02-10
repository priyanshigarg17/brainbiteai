import pandas as pd
import random

rows = 100000
data = []

for _ in range(rows):

    mood = random.choice(["tired", "happy", "stressed", "normal"])
    sleep = random.randint(4, 8)
    energy = random.randint(1, 5)
    hunger = random.randint(1, 5)
    time = random.choice(["morning", "afternoon", "evening", "night"])
    task = random.choice(["study","sleeping","gym","meeting","rest"])

    # -------- STRONG LOGIC --------
    if hunger >= 4 and time in ["evening", "night"]:
        category = "heavy"

    elif mood == "tired" and time == "morning":
        category = "light"

    elif hunger <= 2:
        category = "snack"

    elif energy <= 2:
        category = "light"

    else:
        category = "snack"

    data.append([mood, sleep, energy, hunger, time, task, category])


df = pd.DataFrame(
    data,
    columns=[
 "mood","sleep_hours","energy_level","hunger",
 "time_slot","next_task","food_category"
]
)

df.to_csv("data_insertion/food_category_100k.csv", index=False)

print("✅ Strong logical dataset generated")
print(df["food_category"].value_counts())