import time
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


# Retry temporary API failures
for attempt in range(3):
    try:
        print(f"Request attempt {attempt + 1} of 3", flush=True)

        response = requests.get(
            url, params=params, timeout=120
        )

        response.raise_for_status()
        break

    except requests.exceptions.RequestException as error:

        if isinstance(error, requests.exceptions.HTTPError):
            status = error.response.status_code

            if status not in [429, 500, 502, 503, 504]:
                raise SystemExit(f"API request failed: {error}")

        print(f"API request failed: {error}", flush=True)

        if attempt == 2:
            raise SystemExit(
                "Unable to retrieve live data after three attempts. "
                "Use python run_pipeline.py --cached instead."
            )

        print("Retrying in 5 seconds...", flush=True)
        time.sleep(5)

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