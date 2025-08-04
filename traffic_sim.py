import random
import pandas as pd
import matplotlib.pyplot as plt
from datetime import datetime, timedelta

def generate_traffic_data(days=7):
    times = ["Morning", "Afternoon", "Evening"]
    records = []
    base_time = datetime.now()

    for day in range(days):
        date = base_time + timedelta(days=day)
        for time in times:
            volume = random.randint(200, 500) if time == "Morning" else random.randint(150, 450)
            avg_speed = round(random.uniform(20, 60), 2)
            records.append({
                "Date": date.strftime("%Y-%m-%d"),
                "TimePeriod": time,
                "TrafficVolume": volume,
                "AverageSpeed": avg_speed
            })

    return pd.DataFrame(records)

df = generate_traffic_data()
df.to_csv("traffic_data.csv", index=False)

summary = df.groupby("TimePeriod").agg({"TrafficVolume": "mean", "AverageSpeed": "mean"})
print(summary)

summary.plot(kind='bar', title='Average Traffic Metrics by Time Period')
plt.tight_layout()
plt.savefig("traffic_summary.png")
