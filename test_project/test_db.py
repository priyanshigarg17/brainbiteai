import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from db_connection import get_connection

try:
    conn = get_connection()
    print("✅ Database connected successfully")
    conn.close()
except Exception as e:
    print("❌ Error:", e)