import requests

API_KEY="88723180e3c19e3235dfaf41df75b619"
#(my account's) API_KEY="e891d4b3d2413b6274fdcbf55ca0ea91"
# Note: For some reason, despite creating an openweather account, my default API key just won't work. Test it yourself if you don't believe me.

city = "Tampa"
url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&unit=imperial"

response = requests.get(url)

data = response.json()
# print(data)

# extracting the appropriate fields from the resulting HTTP response
temp = data["main"]["temp"]
humidity = data["main"]["humidity"]
wind_sp = data["wind"]["speed"]

print(f"Weather in {city}:\n    Temperature: {temp}°F\n    Humidity: {humidity}%\n    Wind Speed: {wind_sp} MPH")