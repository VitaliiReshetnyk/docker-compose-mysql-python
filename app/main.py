import os
import time
import mysql.connector
from mysql.connector import Error

DB_HOST = os.getenv("DB_HOST", "mysql")
DB_PORT = int(os.getenv("DB_PORT", "3306"))
DB_NAME = os.getenv("DB_NAME", "testdb")
DB_USER = os.getenv("DB_USER", "testuser")
DB_PASSWORD = os.getenv("DB_PASSWORD", "testpass123")

def connect_with_retry(retries=30, delay=2):
    for i in range(retries):
        try:
            conn = mysql.connector.connect(
                host=DB_HOST,
                port=DB_PORT,
                user=DB_USER,
                password=DB_PASSWORD,
                database=DB_NAME,
            )
            return conn
        except Error:
            time.sleep(delay)
    raise RuntimeError("Cannot connect to MySQL after retries.")

def main():
    conn = connect_with_retry()
    cur = conn.cursor()

    cur.execute("""
        CREATE TABLE IF NOT EXISTS demo_items (
            id INT AUTO_INCREMENT PRIMARY KEY,
            name VARCHAR(100) NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    cur.execute("INSERT INTO demo_items (name) VALUES (%s)", ("first row",))
    cur.execute("INSERT INTO demo_items (name) VALUES (%s)", ("second row",))
    conn.commit()

    cur.execute("SELECT id, name, created_at FROM demo_items ORDER BY id")
    rows = cur.fetchall()

    print("=== demo_items ===")
    for r in rows:
        print(r)

    cur.close()
    conn.close()

if __name__ == "__main__":
    main()
