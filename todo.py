import requests

def get_weather(city_name, api_key):
    base_url = "http://api.openweathermap.org/data/2.5/weather"
    params = {
        "q": city_name,
        "appid": api_key,
        "units": "metric"  # Celsius
    }
    
    try:
        response = requests.get(base_url, params=params)
        data = response.json()

        # Handle invalid city
        if response.status_code == 404:
            print("❌ City not found. Please check the name.")
            return
        elif response.status_code != 200:
            print("⚠️ Error fetching data:", data)
            return
        
        # Extract important info
        city = data["name"]
        temp = data["main"]["temp"]
        humidity = data["main"]["humidity"]
        weather = data["weather"][0]["description"].capitalize()

        print(f"\n🌍 Weather in {city}:")
        print(f"🌡️ Temperature: {temp}°C")
        print(f"💧 Humidity: {humidity}%")
        print(f"☁️ Condition: {weather}\n")

    except requests.exceptions.RequestException as e:
        print("⚠️ Network error:", e)

if __name__ == "__main__":
    API_KEY = "8715ae4b1633c93e0f75ba177aa9d4f8"  # your API key
    city = input("Enter city name: ")
    get_weather(city, API_KEY)
