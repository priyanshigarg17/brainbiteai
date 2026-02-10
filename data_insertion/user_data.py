import csv
import sys
import os

# add project root to path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from db_connection import get_connection

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

USER_INPUTS_CSV = os.path.join(BASE_DIR, "user_inputs.csv")
USER_FEEDBACK_CSV = os.path.join(BASE_DIR, "user_feedback.csv")


def insert_user_inputs(conn):
    cursor = conn.cursor()

    with open(USER_INPUTS_CSV, newline='', encoding="utf-8") as f:
        reader = csv.DictReader(f)

        for row in reader:

            # skip fake header rows
            if row["mood"] == "mood":
                continue

            cursor.execute("""
                INSERT INTO user_inputs (user_id, mood, sleep_hours, energy_level, hunger, time_slot)
                VALUES (%s,%s,%s,%s,%s,%s)
            """, (
                row["user_id"],
                row["mood"],
                row["sleep_hours"],
                row["energy_level"],
                row["hunger"],
                row["time_slot"]
            ))

    conn.commit()
    print("✅ user_inputs inserted")


def insert_user_feedback(conn):
    cursor = conn.cursor()

    with open(USER_FEEDBACK_CSV, newline='', encoding="utf-8") as f:
        reader = csv.DictReader(f)

        for row in reader:

            if row["selected_dish"] == "selected_dish":
                continue

            cursor.execute("""
                INSERT INTO user_feedback (user_id, selected_dish, focus_after, energy_after)
                VALUES (%s,%s,%s,%s)
            """, (
                row["user_id"],
                row["selected_dish"],
                row["focus_after"],
                row["energy_after"]
            ))

    conn.commit()
    print("✅ user_feedback inserted")


if __name__ == "__main__":
    conn = get_connection()

    insert_user_inputs(conn)
    insert_user_feedback(conn)

    conn.close()
    print("🎉 All CSV data inserted successfully")