import requests

def get_coordinates(city):
    geo_url = f"https://geocoding-api.open-meteo.com/v1/search?name={city}&count=1"

    response = requests.get(geo_url)
    data = response.json()

    if "results" not in data:
        return None, None

    latitude = data["results"][0]["latitude"]
    longitude = data["results"][0]["longitude"]

    return latitude, longitude

def get_weather(city):
    latitude, longitude = get_coordinates(city)

    if latitude is None:
        print("City not found!")
        return

    weather_url = f"https://api.open-meteo.com/v1/forecast?latitude={latitude}&longitude={longitude}&current_weather=true"

    response = requests.get(weather_url)
    weather_data = response.json()

    temperature = weather_data["current_weather"]["temperature"]
    windspeed = weather_data["current_weather"]["windspeed"]
    weathercode = weather_data["current_weather"]["weathercode"]

    print("\nWEATHER REPORT")
    print("----------------------------")
    print("City:", city)
    print("Latitude:", latitude)
    print("Longitude:", longitude)
    print("Temperature:", temperature, "°C")
    print("Wind Speed:", windspeed, "km/h")
    print("Weather Code:", weathercode)
    print("----------------------------")


city = input("Enter city name: ")
get_weather(city)