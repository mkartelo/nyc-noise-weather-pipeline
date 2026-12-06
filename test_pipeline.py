import unittest
import pandas as pd

from transform_data import (
    validate_data,
    add_features,
    categorize_temperature,
    transform_data
)


class TestPipeline(unittest.TestCase):

    def setUp(self):
        dates = pd.date_range("2025-01-01", "2025-12-31")

        self.noise = pd.DataFrame({
            "date": dates,
            "borough": "MANHATTAN",
            "complaints": 100
        })

        self.weather = pd.DataFrame({
            "date": dates,
            "avg_temperature": 65.0,
            "max_temperature": 75.0,
            "min_temperature": 55.0,
            "precipitation_mm": 0.0
        })

    def test_valid_data(self):
        validate_data(self.noise, self.weather)

    def test_missing_values(self):
        self.weather.loc[0, "avg_temperature"] = None

        with self.assertRaises(ValueError):
            validate_data(self.noise, self.weather)

    def test_duplicate_records(self):
        self.noise = pd.concat(
            [self.noise, self.noise.iloc[[0]]],
            ignore_index=True
        )

        with self.assertRaises(ValueError):
            validate_data(self.noise, self.weather)

    def test_missing_dates(self):
        self.weather = self.weather.iloc[1:]

        with self.assertRaises(ValueError):
            validate_data(self.noise, self.weather)

    def test_negative_complaints(self):
        self.noise.loc[0, "complaints"] = -10

        with self.assertRaises(ValueError):
            validate_data(self.noise, self.weather)

    def test_temperature_categories(self):
        sample = pd.DataFrame({
            "avg_temperature": [30, 40, 60, 80]
        })

        result = categorize_temperature(sample).tolist()

        self.assertEqual(
            result,
            ["Cold", "Cool", "Warm", "Hot"]
        )

    def test_weekend_detection(self):
        sample = pd.DataFrame({
            "date": pd.to_datetime([
                "2025-01-03",
                "2025-01-04",
                "2025-01-05"
            ]),
            "precipitation_mm": [0, 5, 0]
        })

        result = add_features(sample)

        self.assertEqual(
            result["is_weekend"].tolist(),
            [False, True, True]
        )

        self.assertEqual(
            result["rainy_day"].tolist(),
            [False, True, False]
        )

    def test_merge_and_total_complaints(self):
        merged, daily = transform_data(
            self.noise, self.weather
        )

        self.assertEqual(len(daily), 365)

        self.assertEqual(
            daily["complaints"].sum(),
            self.noise["complaints"].sum()
        )

        self.assertEqual(
            merged["complaints"].sum(),
            self.noise["complaints"].sum()
        )


if __name__ == "__main__":
    unittest.main()