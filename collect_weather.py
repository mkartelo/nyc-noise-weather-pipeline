import requests
import pandas as pd

url = "https://archive-api.open-meteo.com/v1/archive"

params = {
    "latitude": 40.7128,
    "longitude": -74.0060,
    "start_date": "2025-01-01",
    "end_date": "2025-12-31",
    "daily": (
        "temperature_2m_mean,"
        "temperature_2m_max,"
        "temperature_2m_min,"
        "precipitation_sum"
    ),
    "temperature_unit": "fahrenheit",
    "timezone": "America/New_York"
}

response = requests.get(url, params=params, timeout=60)
response.raise_for_status()

data = response.json()
df = pd.DataFrame(data["daily"])

df = df.rename(columns={
    "time": "date",
    "temperature_2m_mean": "avg_temperature",
    "temperature_2m_max": "max_temperature",
    "temperature_2m_min": "min_temperature",
    "precipitation_sum": "precipitation_mm"
})

df["date"] = pd.to_datetime(df["date"])

print("First five rows:")
print(df.head())

print("\nDataset dimensions:")
print(df.shape)

print("\nMissing values:")
print(df.isnull().sum())

print("\nWeather statistics:")
print(df.describe())

df.to_csv("weather_2025.csv", index=False)

print("\nData saved to weather_2025.csv")