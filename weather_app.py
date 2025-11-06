
import requests
import tkinter as tk
from tkinter import ttk, messagebox
from dotenv import load_dotenv
import os

# -----------------------------
# Load API Key
# -----------------------------
load_dotenv()
API_KEY = os.getenv("API_KEY")

# -----------------------------
# Function to Fetch Weather
# -----------------------------
def get_weather():
    city = city_entry.get().strip()
    if not city:
        messagebox.showwarning("Input Error", "Please enter a city name!")
        return

    base_url = "http://api.openweathermap.org/data/2.5/weather"
    params = {
        "q": city,
        "appid": API_KEY,
        "units": "metric"
    }

    try:
        response = requests.get(base_url, params=params)
        data = response.json()

        if response.status_code == 404:
            messagebox.showerror("Error", "City not found. Please check the name.")
            return
        elif response.status_code != 200:
            messagebox.showerror("Error", f"API Error: {data}")
            return

        # Extract weather info
        city_name = data["name"]
        temp = data["main"]["temp"]
        humidity = data["main"]["humidity"]
        weather_desc = data["weather"][0]["description"].capitalize()

        # Display data in labels
        result_label.config(
            text=f"🌍 {city_name}\n🌡️ {temp}°C\n💧 {humidity}% Humidity\n☁️ {weather_desc}"
        )

    except requests.exceptions.RequestException as e:
        messagebox.showerror("Network Error", str(e))

# -----------------------------
# GUI Setup
# -----------------------------
root = tk.Tk()
root.title("Weather App 🌦️")
root.geometry("320x350")
root.resizable(False, False)
root.configure(bg="#f0f4f7")

# -----------------------------
# ttk Styling
# -----------------------------
style = ttk.Style()
style.theme_use("alt")

# 🎨 Styled Entry (city input)
style.configure(
    "Rounded.TEntry",
    relief="solid",
    bordercolor="black",
    borderwidth=2,
    padding=5,
    font=("Arial", 12)
)

# 🎨 Styled Button
style.configure(
    "Rounded.TButton",
    font=("Arial", 12, "bold"),
    foreground="white",
    background="#4CAF50",
    borderwidth=2,
    relief="solid",
    padding=6
)
style.map(
    "Rounded.TButton",
    background=[("active", "#45a049")],
    bordercolor=[("active", "black")]
)

# -----------------------------
# Widgets
# -----------------------------
title_label = tk.Label(root, text="Weather App", font=("Arial", 18, "bold"), bg="#f0f4f7", fg="#333")
title_label.pack(pady=15)

# Entry box
city_entry = ttk.Entry(root, style="Rounded.TEntry", justify="center", width=25)
city_entry.pack(pady=5)
city_entry.focus()

# Button
get_btn = ttk.Button(root, text="Get Weather", style="Rounded.TButton", command=get_weather)
get_btn.pack(pady=10)

# Result Label
result_label = tk.Label(root, text="", font=("Arial", 12), bg="#f0f4f7", justify="center")
result_label.pack(pady=20)

# Footer
footer_label = tk.Label(root, text="Powered by OpenWeatherMap", font=("Arial", 8), bg="#f0f4f7", fg="gray")
footer_label.pack(side="bottom", pady=5)

# -----------------------------
# Run App
# -----------------------------
root.mainloop()
