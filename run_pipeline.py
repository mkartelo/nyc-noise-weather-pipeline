import subprocess
import sys
import argparse
from pathlib import Path

project_dir = Path(__file__).resolve().parent

parser = argparse.ArgumentParser(
    description="NYC noise and weather data pipeline"
)

parser.add_argument(
    "--cached",
    action="store_true",
    help="Use previously downloaded data instead of live APIs"
)

args = parser.parse_args()

if args.cached:
    print("Using previously downloaded data.")
    print("Live API requests will be skipped.")

    for filename in ["noise_2025.csv", "weather_2025.csv"]:
        if not (project_dir / filename).exists():
            sys.exit(f"Missing cached file: {filename}")

    steps = [
        ("Cleaning and merging datasets", "transform_data.py")
    ]

else:
    steps = [
        ("Collecting NYC noise complaints", "collect_noise.py"),
        ("Collecting historical weather data", "collect_weather.py"),
        ("Cleaning and merging datasets", "transform_data.py")
    ]

for description, script in steps:
    print(f"\n--- {description} ---", flush=True)

    try:
        subprocess.run(
            [sys.executable, str(project_dir / script)],
            cwd=project_dir,
            check=True
        )

    except subprocess.CalledProcessError:
        sys.exit(f"Pipeline failed during: {description}")

print("\nPipeline completed successfully!")
print("Launch the dashboard with:")
print("python -m streamlit run dashboard.py")