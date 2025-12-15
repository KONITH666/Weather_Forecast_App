import requests

api_key = '5b79a427d4b145681f7d5f5f73e9ac0f'

city = input("Enter city: ").strip()

# Make API request
url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&units=imperial&appid={api_key}"
response = requests.get(url)
data = response.json()

# Check for invalid city
if data.get('cod') == '404':
    print("❌ City not found. Please check your spelling!")
else:
    weather = data['weather'][0]['main']
    temp = round(data['main']['temp'])
    feels_like = round(data['main']['feels_like'])
    humidity = data['main']['humidity']
    wind_speed = data['wind']['speed']

    print(f"\n🌤 Weather Report for {city.title()}")
    print("------------------------------")
    print(f"Condition   : {weather}")
    print(f"Temperature : {temp}°F")
    print(f"Feels Like  : {feels_like}°F")
    print(f"Humidity    : {humidity}%")
    print(f"Wind Speed  : {wind_speed} mph")
    print("------------------------------")
