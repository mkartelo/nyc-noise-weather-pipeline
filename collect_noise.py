import requests
import pandas as pd

url = "https://data.cityofnewyork.us/resource/erm2-nwe9.json"

params = {
    "$select": "date_trunc_ymd(created_date) as date, borough, count(*) as complaints",
    "$where": (
        "complaint_type like 'Noise%' "
        "AND created_date >= '2025-01-01T00:00:00' "
        "AND created_date < '2026-01-01T00:00:00'"
    ),
    "$group": "date, borough",
    "$order": "date, borough",
    "$limit": 5000
}

response = requests.get(url, params=params, timeout=120)
response.raise_for_status()

df = pd.DataFrame(response.json())

df["date"] = pd.to_datetime(df["date"])
df["complaints"] = pd.to_numeric(df["complaints"])

print("First five rows:")
print(df.head())

print("\nDataset dimensions:")
print(df.shape)

print("\nTotal noise complaints:")
print(df["complaints"].sum())

print("\nComplaints by borough:")
print(df.groupby("borough")["complaints"].sum())

df.to_csv("noise_2025.csv", index=False)

print("\nData saved to noise_2025.csv")