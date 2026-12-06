import requests
import pandas as pd

url = "https://data.cityofnewyork.us/resource/erm2-nwe9.json"

params = {
    "$select": "unique_key,created_date,complaint_type,borough",
    "$where": "complaint_type like 'Noise%'",
    "$limit": 1000
}

response = requests.get(url, params=params, timeout=60)
response.raise_for_status()

data = response.json()
df = pd.DataFrame(data)

print("First five rows:")
print(df.head())

print("\nDataset dimensions:")
print(df.shape)

print("\nMissing values:")
print(df.isnull().sum())

print("\nComplaint types:")
print(df["complaint_type"].value_counts())