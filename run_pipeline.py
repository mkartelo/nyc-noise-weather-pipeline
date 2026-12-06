import subprocess
import sys
from pathlib import Path

project_dir = Path(__file__).resolve().parent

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