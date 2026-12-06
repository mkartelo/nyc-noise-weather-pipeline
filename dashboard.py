import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="The Sound of NYC",
    page_icon="🏙️",
    layout="wide"
)

# Load processed data
daily = pd.read_csv("daily_2025.csv", parse_dates=["date"])
merged = pd.read_csv("merged_2025.csv", parse_dates=["date"])

# Dashboard title
st.title("The Sound of NYC")
st.subheader("Weather and Noise Complaint Analysis | 2025")

st.write(
    "Exploring how weather, temperature, location and "
    "day of the week relate to reported NYC noise complaints."
)

# Interactive month filter
months = ["All months"] + daily["month"].unique().tolist()

selected_month = st.sidebar.selectbox(
    "Select a month",
    months
)

if selected_month == "All months":
    filtered = daily.copy()
    filtered_merged = merged.copy()
else:
    filtered = daily[daily["month"] == selected_month].copy()
    filtered_merged = merged[
        merged["month"] == selected_month
    ].copy()

# Key statistics
col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Total complaints",
    f"{filtered['complaints'].sum():,}"
)

col2.metric(
    "Average daily complaints",
    f"{filtered['complaints'].mean():,.0f}"
)

col3.metric(
    "Average temperature",
    f"{filtered['avg_temperature'].mean():.1f} °F"
)

col4.metric(
    "Days analyzed",
    len(filtered)
)

st.divider()

# Monthly trends
monthly = daily.groupby(
    daily["date"].dt.strftime("%Y-%m")
)["complaints"].sum().reset_index()

fig = px.line(
    monthly,
    x="date",
    y="complaints",
    markers=True,
    title="Monthly Noise Complaints - Full Year",
    labels={"date": "Month", "complaints": "Complaints"}
)

st.plotly_chart(fig)

# Borough comparison
boroughs = filtered_merged[
    filtered_merged["borough"] != "Unspecified"
]

borough_summary = boroughs.groupby(
    "borough", as_index=False
)["complaints"].sum()

borough_summary = borough_summary.sort_values(
    "complaints", ascending=False
)

fig = px.bar(
    borough_summary,
    x="borough",
    y="complaints",
    color="borough",
    title="Noise Complaints by Borough"
)

st.plotly_chart(fig)

# Temperature comparison
temperature = filtered.groupby(
    "temperature_category"
).agg(
    mean=("complaints", "mean"),
    count=("complaints", "count")
).reset_index()

fig = px.bar(
    temperature,
    x="temperature_category",
    y="mean",
    color="temperature_category",
    category_orders={
        "temperature_category": ["Cold", "Cool", "Warm", "Hot"]
    },
    color_discrete_map={
        "Cold": "#6495ED",
        "Cool": "#65B5B0",
        "Warm": "#E9B44C",
        "Hot": "#E76F51"
    },
    hover_data=["count"],
    title="Average Complaints by Temperature",
    labels={
        "temperature_category": "Temperature Category",
        "mean": "Average Daily Complaints",
        "count": "Number of Days"
    }
)

st.plotly_chart(fig)

st.caption(
    "Cold: below 40°F | Cool: 40 to below 60°F | "
    "Warm: 60 to below 80°F | Hot: 80°F and above"
)

# Weather and weekday comparisons
left, right = st.columns(2)

rain = filtered.groupby(
    "rainy_day", as_index=False
)["complaints"].mean()

rain["rainy_day"] = rain["rainy_day"].map({
    True: "Wet",
    False: "Dry"
})

fig = px.bar(
    rain,
    x="rainy_day",
    y="complaints",
    color="rainy_day",
    title="Wet vs. Dry Days",
    labels={
        "rainy_day": "Weather",
        "complaints": "Average Daily Complaints"
    }
)

left.plotly_chart(fig)

weekend = filtered.groupby(
    "is_weekend", as_index=False
)["complaints"].mean()

weekend["is_weekend"] = weekend["is_weekend"].map({
    True: "Weekend",
    False: "Weekday"
})

fig = px.bar(
    weekend,
    x="is_weekend",
    y="complaints",
    color="is_weekend",
    title="Weekdays vs. Weekends",
    labels={
        "is_weekend": "Day Type",
        "complaints": "Average Daily Complaints"
    }
)

right.plotly_chart(fig)

# Temperature scatterplot
fig = px.scatter(
    filtered,
    x="avg_temperature",
    y="complaints",
    color="temperature_category",
    hover_data=["date"],
    title="Relationship Between Temperature and Noise",
    labels={
        "avg_temperature": "Average Temperature (°F)",
        "complaints": "Daily Noise Complaints",
        "temperature_category": "Temperature Category"
    }
)

st.plotly_chart(fig)

correlation = filtered["avg_temperature"].corr(
    filtered["complaints"]
)

st.write(f"Temperature correlation coefficient: {correlation:.3f}")

# Display underlying data
with st.expander("View processed dataset"):
    st.dataframe(filtered)

# Data sources and limitations
st.divider()

st.subheader("Data Sources and Limitations")

st.markdown("""
- NYC Open Data: 311 service requests
- Open-Meteo: historical weather data
- Complaint counts represent reported noise, not measured noise levels.
- Weather data represents one reference location in NYC.
- Wet days include any recorded precipitation, including snow.
- Unspecified boroughs are excluded from the borough chart only.
- Observed relationships do not establish causation.
""")