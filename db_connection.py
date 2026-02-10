import pymysql
from dotenv import load_dotenv
import os

# explicitly load .env
load_dotenv()

def get_connection():
    conn = pymysql.connect(
        host=os.getenv("DB_HOST"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        database=os.getenv("DB_NAME"),
        port=3306,
        cursorclass=pymysql.cursors.DictCursor
    )

    return conn