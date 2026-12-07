import os
import random
from datetime import date, timedelta
import pandas as pd

os.makedirs("data", exist_ok=True)
random.seed(42)

locations = ["Chennai", "Perambalur", "Coimbatore"]
start_date = date(2026, 1, 1)
rows = []

for loc in locations:
    for i in range(70):
        current_date = start_date + timedelta(days=i)
        temp_max = round(random.uniform(28.0, 43.0), 1)
        temp_min = round(temp_max - random.uniform(5.0, 10.0), 1)
        rain = round(random.choices([0.0, random.uniform(2, 40), random.uniform(65, 110)], weights=[60, 28, 12])[0], 1)
        humidity = random.randint(35, 95)
        wind = round(random.uniform(5.0, 35.0), 1)
        rows.append({
            "date": current_date.isoformat(),
            "location": loc,
            "temp_max_c": temp_max,
            "temp_min_c": temp_min,
            "rain_mm": rain,
            "humidity_pct": humidity,
            "wind_kmph": wind,
        })

# Add an extreme rainfall edge case (300 mm) for testing
rows[10]["rain_mm"] = 300.0

df = pd.DataFrame(rows)
df.to_csv("data/weather_daily.csv", index=False)
print(f"Generated data/weather_daily.csv with {len(df)} rows.")