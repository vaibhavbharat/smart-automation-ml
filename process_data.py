import pandas as pd
from database import connect_db

def load_dataframe():
    conn = connect_db()
    df = pd.read_sql_query("SELECT * FROM weather_data ORDER BY datetime ASC", conn)
    conn.close()
    return df

def analyze_data():
    df = load_dataframe()
    if df.empty:
        return {"avg_temp": None, "max_temp": None, "min_temp": None, "avg_humidity": None, "records": []}
    res = {
        "avg_temp": round(df["temperature"].mean(),2),
        "max_temp": round(df["temperature"].max(),2),
        "min_temp": round(df["temperature"].min(),2),
        "avg_humidity": round(df["humidity"].dropna().mean(),2) if "humidity" in df.columns else None,
        "records": df.to_dict(orient="records")
    }
    return res

if __name__ == "__main__":
    print(analyze_data())