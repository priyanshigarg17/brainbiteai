import pandas as pd
from sqlalchemy import create_engine
import os
from dotenv import load_dotenv

load_dotenv()

DATABASE_URL = f"mysql+pymysql://{os.getenv('DB_USER')}:{os.getenv('DB_PASSWORD')}@{os.getenv('DB_HOST')}/{os.getenv('DB_NAME')}"
engine = create_engine(DATABASE_URL)

# CSV path (jahan tumne download kiya hai)
df = pd.read_csv("data_insertion/food_category_100k.csv")

df.to_sql("food_bootstrap", engine, if_exists="append", index=False)

print("✅ 100k CSV inserted into food_bootstrap")
