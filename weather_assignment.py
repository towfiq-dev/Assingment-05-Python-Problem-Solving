import requests
import json

# API er URL
url = "https://wttr.in/Dhaka?format=j1"

# API te GET request pathano
response = requests.get(url)

# Response theke JSON data neya
data = response.json()

# Current weather er data ber kora
current = data["current_condition"][0]

# City name ber kora
city = data["nearest_area"][0]["areaName"][0]["value"]

# Temperature, weather description, humidity, wind speed ber kora
temperature = current["temp_C"]
weather = current["weatherDesc"][0]["value"]
humidity = current["humidity"]
wind_speed = current["windspeedKmph"]

# Output dekhano
print("Weather Information")
print("City:", city)
print("Temperature:", str(temperature) + "°C")
print("Weather:", weather)
print("Humidity:", str(humidity) + "%")
print("Wind Speed:", str(wind_speed) + " km/h")
