import requests

API_KEY = "0c0e7c3fceeeb9193ad0f190c8ddb544"
city = "Madurai"

url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"

data = requests.get(url).json()

temp = data["main"]["temp"]
weather = data["weather"][0]["main"]

print("Temperature:", temp)
print("Weather:", weather)

# 🌧 Smart decision
if weather == "Rain":
    print("🚫 Rain coming → Skip irrigation")
elif temp > 35:
    print("🔥 Hot weather → Increase watering")
else:
    print("✅ Normal irrigation")