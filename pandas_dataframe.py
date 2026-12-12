import pandas as pd
from datetime import datetime, timedelta
import requests
import matplotlib.pyplot as plt 

# Get the temperature for last week
today_date = datetime.now()
week_ago_date = today_date - timedelta(days = 7)
start_date = week_ago_date.strftime("%Y-%m-%d")
end_date = today_date.strftime("%Y-%m-%d")

url = f"https://api.open-meteo.com/v1/forecast?latitude=48.85&longitude=2.35&start_date={start_date}&end_date={end_date}&daily=temperature_2m_max,temperature_2m_min"
response = requests.get(url)
data = response.json()
# print(data)
# Convert the json data into dataframe.

daily_date = data['daily']

df = pd.DataFrame({
    "date" : daily_date["time"],
    "temp_max" : daily_date["temperature_2m_max"],
    "temp_min" : daily_date["temperature_2m_min"]
})

df["date"] = pd.to_datetime(df["date"])
print(df)

# Visualize the data using matplotlib
plt.figure(figsize =(10,10))
plt.plot(df["date"], df["temp_max"], marker ='o', label="Max temp")
plt.plot(df["date"], df["temp_min"], marker ='o', label="Min temp")

plt.xlabel("Date")
plt.ylabel("Temperature (C)")
plt.title("Paris Weather - last 7 days")

plt.xticks(rotation = 45)
plt.savefig("weather.png")
plt.show()