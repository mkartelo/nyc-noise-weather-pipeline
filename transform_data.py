import pandas as pd

# Load both datasets
noise = pd.read_csv("noise_2025.csv", parse_dates=["date"])
weather = pd.read_csv("weather_2025.csv", parse_dates=["date"])

# Standardize borough names
noise["borough"] = noise["borough"].str.strip().str.title()

# Validate data quality
expected_dates = pd.date_range("2025-01-01", "2025-12-31")

if noise.isnull().any().any() or weather.isnull().any().any():
    raise ValueError("Missing values detected")

if noise.duplicated(["date", "borough"]).any():
    raise ValueError("Duplicate noise records detected")

if weather["date"].duplicated().any():
    raise ValueError("Duplicate weather dates detected")

if set(noise["date"]) != set(expected_dates):
    raise ValueError("Incomplete noise date range")

if set(weather["date"]) != set(expected_dates):
    raise ValueError("Incomplete weather date range")

# Merge noise and weather data by date
merged = pd.merge(
    noise,
    weather,
    on="date",
    how="left",
    validate="many_to_one"
)

# Create additional variables for analysis
merged["month"] = merged["date"].dt.month_name()
merged["day_of_week"] = merged["date"].dt.day_name()
merged["is_weekend"] = merged["date"].dt.day_of_week >= 5
merged["rainy_day"] = merged["precipitation_mm"] > 0

# Calculate total daily complaints across NYC
daily = noise.groupby("date", as_index=False)["complaints"].sum()

daily = daily.merge(
    weather,
    on="date",
    how="left",
    validate="one_to_one"
)

daily["month"] = daily["date"].dt.month_name()
daily["day_of_week"] = daily["date"].dt.day_name()
daily["is_weekend"] = daily["date"].dt.day_of_week >= 5
daily["rainy_day"] = daily["precipitation_mm"] > 0

# Categorize days based on average temperature
daily["temperature_category"] = pd.cut(
    daily["avg_temperature"],
    bins=[float("-inf"), 40, 60, 80, float("inf")],
    labels=["Cold", "Cool", "Warm", "Hot"],
    right=False
)

# Compare complaints across temperature categories
temperature_summary = daily.groupby(
    "temperature_category", observed=True
)["complaints"].agg(["count", "mean", "sum"])

temperature_summary.columns = [
    "number_of_days",
    "average_daily_complaints",
    "total_complaints"
]

print("\nComplaints by temperature category:")
print(temperature_summary.round(2))
# Save processed datasets
merged.to_csv("merged_2025.csv", index=False)
daily.to_csv("daily_2025.csv", index=False)

# Display results
print("Data validation passed!")

print("\nMerged dataset dimensions:")
print(merged.shape)

print("\nDaily dataset dimensions:")
print(daily.shape)

print("\nFirst five rows:")
print(daily.head())

print("\nTotal complaints:")
print(daily["complaints"].sum())

print("\nAverage complaints on weekdays vs weekends:")
print(daily.groupby("is_weekend")["complaints"].mean())

print("\nAverage complaints on wet vs dry days:")
print(daily.groupby("rainy_day")["complaints"].mean())

print("\nTemperature and complaint correlation:")
print(daily["avg_temperature"].corr(daily["complaints"]))

print("\nBoth processed datasets saved successfully!")