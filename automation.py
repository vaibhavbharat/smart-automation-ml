import time
import schedule
from database import create_table, connect_db
from fetch_data import get_weather

def save_weather():
    data = get_weather()
    conn = connect_db()
    cur = conn.cursor()
    cur.execute("INSERT INTO weather_data (temperature, humidity, datetime) VALUES (?, ?, ?)",
                (data["temp"], data["humidity"], data["time"]))
    conn.commit()
    conn.close()
    print(f"Saved: {data}")

def job():
    save_weather()

def main():
    create_table()
    schedule.every().minute.do(job)
    print("Starting automation (runs every minute).")
    while True:
        schedule.run_pending()
        time.sleep(1)

if __name__ == '__main__':
    main()