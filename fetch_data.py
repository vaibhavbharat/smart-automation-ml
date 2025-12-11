import requests
import datetime

def get_weather():
    latitude = 12.9716
    longitude = 77.5946
    url = (
        "https://api.open-meteo.com/v1/forecast"
        f"?latitude={latitude}&longitude={longitude}"
        "&current_weather=true"
    )
    resp = requests.get(url, timeout=10)
    resp.raise_for_status()
    data = resp.json()
    # open-meteo current_weather contains temperature and windspeed, but no humidity
    current = data.get("current_weather", {})
    temp = current.get("temperature")
    now = datetime.datetime.now().isoformat(sep=" ", timespec="seconds")
    # humidity not provided; use None
    humidity = None
    return {"temp": temp, "humidity": humidity, "time": now}

if __name__ == "__main__":
    print(get_weather())