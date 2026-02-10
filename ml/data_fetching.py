import pandas as pd
from sqlalchemy import create_engine
import os
from dotenv import load_dotenv

load_dotenv()

DATABASE_URL = f"mysql+pymysql://{os.getenv('DB_USER')}:{os.getenv('DB_PASSWORD')}@{os.getenv('DB_HOST')}/{os.getenv('DB_NAME')}"

engine = create_engine(DATABASE_URL)


def load_training_data():

    count = pd.read_sql(
        "SELECT COUNT(*) c FROM user_feedback;",
        engine
    )["c"][0]

    # cold start
    if count < 200:
        print("Cold start: using bootstrap")
        return pd.read_sql("SELECT * FROM food_bootstrap;", engine)

    query = """
    SELECT
    ui.mood,
    ui.sleep_hours,
    ui.energy_level,
    ui.hunger,
    ui.time_slot,
    ui.next_task,
    r.category AS predicted_category,
    uf.food_category AS actual_food
    FROM user_inputs ui
    JOIN recommendations r ON ui.user_id = r.user_id
    JOIN user_feedback uf ON ui.user_id = uf.user_id
    """

    return pd.read_sql(query, engine)

def save_recommendation(df):
    df.to_sql("recommendations", engine, if_exists="append", index=False)

if __name__ == "__main__":
    df = load_training_data()
    print(df.head(5))
    print("Rows:", len(df))
