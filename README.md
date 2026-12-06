# The Sound of NYC

## Project Overview

For this project, I wanted to explore whether weather conditions
have a relationship with the number of noise complaints reported
in New York City. Being from NYC, I thought it would be interesting
to see if certain weather conditions, times of the year, or days
of the week are associated with more noise complaints.

I built a data pipeline that combines NYC 311 noise complaint
data with historical weather data for the entire year of 2025.
The goal was to identify patterns based on temperature,
precipitation, borough, month, and day of the week.

This project could be useful for NYC residents, people looking
to move to the city, and city planners who want to better
understand patterns in reported noise complaints.

## Data Sources

I used two publicly available data sources:

- NYC Open Data: 311 Service Requests
  https://data.cityofnewyork.us/resource/erm2-nwe9.json

- Open-Meteo Historical Weather API
  https://open-meteo.com/en/docs/historical-weather-api

Both datasets were collected through API requests using Python.
The data covers January 1 through December 31, 2025.

For the NYC 311 dataset, I filtered the records to include
complaint types beginning with "Noise". For the weather data,
I collected daily average, minimum, and maximum temperatures,
as well as daily precipitation.

## Installation

This project was developed and tested in GitHub Codespaces
using Python 3.14.2.

To install the required libraries, run:

```bash
python -m pip install -r requirements.txt
```

## How to Run the Project

First, run the following command:

```bash
python run_pipeline.py
```

This automatically runs the entire data pipeline, including
collecting, cleaning, validating, merging, and saving the data.

If the external APIs are temporarily unavailable, the pipeline
can also be run using previously collected data:

```bash
python run_pipeline.py --cached
```

This option skips the live API requests and uses the previously
downloaded noise and weather datasets to complete the cleaning,
validation, merging, and analysis.

The pipeline also includes automatic retries in case of
temporary connection issues with the NYC Open Data API.

Once the pipeline has finished running, launch the dashboard:

```bash
python -m streamlit run dashboard.py
```

If using GitHub Codespaces, open the forwarded port 8501
in your browser to view the dashboard.

The dashboard allows users to explore the results for the
entire year or filter the data by a specific month.

## Project Files

- explore_noise.py: My initial exploration of the NYC 311 API.
- collect_noise.py: Collects and groups noise complaints by
  date and borough.
- collect_weather.py: Collects historical weather data.
- transform_data.py: Cleans, validates, merges, and transforms
  the two datasets.
- run_pipeline.py: Runs the entire data pipeline automatically.
- dashboard.py: Creates the interactive dashboard using
  Streamlit and Plotly.
- test_pipeline.py: Contains automated tests for the pipeline.
- requirements.txt: Lists the Python libraries needed to
  run the project.
- noise_2025.csv: Collected noise complaint data.
- weather_2025.csv: Collected historical weather data.
- merged_2025.csv: Combined noise and weather data by borough.
- daily_2025.csv: Combined daily noise and weather data
  for NYC as a whole.

## Key Findings

The collected data included 833,019 reported noise complaints
across 365 days in 2025.

Some of the most interesting findings were:

- The Bronx had the highest number of reported noise
  complaints, followed by Brooklyn and Manhattan.

- Weekends averaged approximately 3,249 complaints per day,
  compared to 1,897 on weekdays. This means weekends had
  approximately 71.3% more reported complaints.

- Dry days averaged approximately 2,404 complaints, while
  wet days averaged approximately 2,142 complaints.
  Wet days had approximately 10.9% fewer complaints.

I also wanted to see whether different temperature ranges
were associated with different numbers of complaints.
I divided the days into four categories based on their
average daily temperature:

| Temperature Category | Temperature Range | Average Daily Complaints |
| --- | --- | ---: |
| Cold | Below 40°F | 2,294 |
| Cool | 40°F to below 60°F | 2,061 |
| Warm | 60°F to below 80°F | 2,481 |
| Hot | 80°F and above | 2,034 |

Interestingly, warm days had the highest average number
of complaints, while hot days had the lowest.

I also calculated the overall correlation between the
actual average temperature of each day and its corresponding
number of noise complaints. Unlike the temperature category
analysis, this calculation used the individual temperatures
of all 365 days rather than grouping them.

The correlation coefficient was approximately 0.075,
indicating a very weak positive linear relationship between
daily temperature and noise complaints.

I found this particularly interesting because the results
showed that hotter temperatures were not necessarily
associated with more noise complaints. The temperature
categories helped reveal patterns that were not as noticeable
when looking at the overall correlation alone.

These findings show relationships within the data but do not
prove that weather conditions directly cause changes in
noise complaints. The results may also change if the original
data sources are updated.

## Development Process

I started by retrieving a small sample of 1,000 noise
complaints from the NYC 311 API. This allowed me to understand
how the data was structured, what columns were available,
and whether there were any missing values in the sample.

I then expanded the collection process to cover the entire
year of 2025. Instead of downloading every individual complaint,
I used the API to group and count complaints by date and borough.
This made the data collection process more efficient.

After collecting the historical weather data, I cleaned and
merged the two datasets using the date column that they
had in common.

Initially, the analysis compared wet and dry days, weekdays
and weekends, and calculated the overall correlation between
temperature and noise complaints. However, I realized that
the overall temperature correlation did not tell me how
complaints differed between cold, cool, warm, and hot days.
I expanded the analysis to include these temperature categories.

Once the analysis was working, I created an interactive
dashboard using Streamlit and Plotly to make the results
easier to understand and explore.

I also went back to improve the structure of the existing
code by organizing the transformation process into reusable
functions, adding additional data validation, automating the
pipeline, and creating unit tests.

During my final testing, I ran into an issue where the NYC
Open Data API timed out twice. To address this, I added
automatic retries and an option to run the pipeline using
previously collected data.

I successfully tested the cached data option and confirmed
that it produced the same analytical results without needing
to access the external APIs. This made the project more
reliable and easier to reproduce even when the APIs were
not responding.

The GitHub commit history shows how the project developed
from the initial data exploration to the final version.

## Automated Testing

To make sure the transformation process was working correctly,
I added eight automated unit tests.

The tests check for:

- Valid data
- Missing values
- Duplicate records
- Missing dates
- Negative complaint counts
- Correct temperature classifications
- Correct identification of weekends and wet days
- Preservation of complaint totals after merging

To run the tests, use:

```bash
python -m unittest test_pipeline -v
```

All eight tests passed during development.

## Limitations and Future Improvements

Although the project revealed some interesting patterns,
there are several limitations.

First, noise complaints do not directly measure how loud
an area is. Some people may be more likely to report noise
than others, which could affect the results.

Another limitation is that the weather data comes from
one reference location in NYC. Weather conditions may vary
slightly across the five boroughs.

The borough comparison also does not account for differences
in population size. A borough with more complaints is not
necessarily noisier on a per-person basis.

There were also different numbers of days in each temperature
category. For example, there were only 26 hot days compared
to 139 warm days. This is important to consider when
interpreting the results.

Additionally, wet days include any recorded precipitation,
including snow, rather than only rain. Other factors such
as holidays, public events, and seasonal activities could
also influence the number of complaints.

If I were to continue working on this project, I would first
look at multiple years of data to see whether the same
patterns appear consistently. I would then account for
population differences between boroughs and explore other
factors, such as holidays and major events.

I would also improve the testing process by adding tests
for API failures and dashboard functionality.

## AI Use Statement


I used ChatGPT throughout this project to help organize my
approach, break the project into smaller steps, understand
Python concepts, generate and refine code, troubleshoot
issues, and organize project documentation.

Throughout the development process, I ran and tested the
code in GitHub Codespaces, reviewed the results, and made
decisions about what additional analyses I wanted to include.

One example of when AI assistance needed to be corrected
was when a Pandas warning appeared regarding the deprecated
dayofweek attribute. I replaced it with day_of_week and
ran the code again to make sure it worked correctly.

I also used AI to help organize the pipeline into reusable
functions, develop automated tests, and improve the overall
structure and reproducibility of the project.

Using AI throughout the process helped me better understand
how the different parts of a data pipeline work together,
from collecting and transforming data to presenting the
final results through an interactive dashboard.