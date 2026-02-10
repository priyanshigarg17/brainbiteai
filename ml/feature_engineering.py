import pandas as pd
def engineer_features(df):

    for col in ["id", "user_id", "created_at"]:
        if col in df.columns:
            df = df.drop(columns=[col])

    # interaction features
    df["energy_hunger"] = df["energy_level"] * df["hunger"]
    df["sleep_energy"] = df["sleep_hours"] * df["energy_level"]

    # bucket sleep
    df["sleep_bucket"] = pd.cut(
        df["sleep_hours"],
        bins=[0,4,6,8,24],
        labels=["very_low","low","normal","high"]
    )

    return df
