import pandas as pd


def validate_data(noise, weather):
    """Check the quality and completeness of both datasets."""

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

    if (noise["complaints"] < 0).any():
        raise ValueError("Negative complaint counts detected")

    if (weather["precipitation_mm"] < 0).any():
        raise ValueError("Invalid precipitation values detected")

    print("Data validation passed!")


def add_features(df):
    """Create calendar and weather variables for analysis."""

    df = df.copy()

    df["month"] = df["date"].dt.month_name()
    df["day_of_week"] = df["date"].dt.day_name()
    df["is_weekend"] = df["date"].dt.day_of_week >= 5
    df["rainy_day"] = df["precipitation_mm"] > 0

    return df


def categorize_temperature(df):
    """Group days into four temperature categories."""

    return pd.cut(
        df["avg_temperature"],
        bins=[float("-inf"), 40, 60, 80, float("inf")],
        labels=["Cold", "Cool", "Warm", "Hot"],
        right=False
    )


def transform_data(noise, weather):
    """Clean, validate, aggregate and merge the datasets."""

    noise = noise.copy()
    weather = weather.copy()

    noise["borough"] = noise["borough"].str.strip().str.title()

    validate_data(noise, weather)

    merged = pd.merge(
        noise,
        weather,
        on="date",
        how="left",
        validate="many_to_one"
    )

    merged = add_features(merged)

    daily = noise.groupby(
        "date", as_index=False
    )["complaints"].sum()

    daily = daily.merge(
        weather,
        on="date",
        how="left",
        validate="one_to_one"
    )

    daily = add_features(daily)

    daily["temperature_category"] = categorize_temperature(daily)

    if daily["complaints"].sum() != noise["complaints"].sum():
        raise ValueError("Complaint totals changed during transformation")

    return merged, daily


def display_summary(daily):
    """Display the main analytical findings."""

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

    print("\nTotal complaints:")
    print(daily["complaints"].sum())

    print("\nAverage complaints on weekdays vs weekends:")
    print(daily.groupby("is_weekend")["complaints"].mean())

    print("\nAverage complaints on wet vs dry days:")
    print(daily.groupby("rainy_day")["complaints"].mean())

    print("\nTemperature and complaint correlation:")
    print(daily["avg_temperature"].corr(daily["complaints"]))


def main():
    """Run the transformation and save processed datasets."""

    noise = pd.read_csv(
        "noise_2025.csv", parse_dates=["date"]
    )

    weather = pd.read_csv(
        "weather_2025.csv", parse_dates=["date"]
    )

    merged, daily = transform_data(noise, weather)

    merged.to_csv("merged_2025.csv", index=False)
    daily.to_csv("daily_2025.csv", index=False)

    print("\nMerged dataset dimensions:")
    print(merged.shape)

    print("\nDaily dataset dimensions:")
    print(daily.shape)

    display_summary(daily)

    print("\nBoth processed datasets saved successfully!")


if __name__ == "__main__":
    main()