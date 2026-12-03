import sqlite3

DB_NAME = "bmi_database.db"


def create_database():
    try:
        conn = sqlite3.connect(DB_NAME)
        cursor = conn.cursor()
        cursor.execute("""
                CREATE TABLE IF NOT EXISTS bmi_records(
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT NOT NULL,
                weight REAL NOT NULL,
                height REAL NOT NULL,
                bmi REAL NOT NULL,
                category TEXT NOT NULL,
                record_date TEXT NOT NULL)""")

        conn.commit()
        conn.close()

    except sqlite3.Error as error:
        raise RuntimeError(f"Database creation failed:{error}") from error


def save_record(username, weight, height, bmi, category):
    try:
        conn = sqlite3.connect(DB_NAME)
        cursor = conn.cursor()
        cursor.execute(
            """
            INSERT INTO bmi_records
            (username, weight, height, bmi, category, record_date)
            VALUES (?, ?, ?, ?, ?, datetime('now', 'localtime'))
        """,
            (username, weight, height, bmi, category),
        )
        conn.commit()
        conn.close()

    except sqlite3.Error as error:
        raise RuntimeError(f"Could not save BMI record: {error}") from error


def get_user_records(username):
    try:
        conn = sqlite3.connect(DB_NAME)
        cursor = conn.cursor()
        cursor.execute(
            """
            SELECT bmi, record_date
            FROM bmi_records
            WHERE username = ?
            ORDER BY record_date ASC, id ASC
        """,
            (username,),
        )

        records = cursor.fetchall()
        conn.close()
        return records

    except sqlite3.Error as error:
        raise RuntimeError(f"Could not read BMI records: {error}") from error
