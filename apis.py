import requests
# Build the API URL with our parameters

def get_weather(latitude,longitude):
    url = f"https://api.open-meteo.com/v1/forecast?latitude={latitude}&longitude={longitude}&current=temperature_2m"
    response = requests.get(url)
    data = response.json()
    return data['current']['temperature_2m']

pamuru_weather = get_weather(15.0955,79.4090)
sydney_weather = get_weather(33.87,151.21)
print(f"Pamuru Weather: {pamuru_weather}")
print(f"Sydney Weather: {sydney_weather}")
