import sqlite3

DB_NAME = "weather.db"

def connect_db():
    return sqlite3.connect(DB_NAME)

def create_table():
    conn = connect_db()
    cur = conn.cursor()
    cur.execute(
        """CREATE TABLE IF NOT EXISTS weather_data (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            temperature REAL,
            humidity REAL,
            datetime TEXT
        )"""
    )
    conn.commit()
    conn.close()

if __name__ == "__main__":
    create_table()
    print("Database and table ready.")