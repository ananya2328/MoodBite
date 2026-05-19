import requests
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime


# ---- Weather API Integration ----
def fetch_weather(city, api_key):
    url = f'http://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric'
    response = requests.get(url)
    response.raise_for_status()
    data = response.json()
    return {
        'temperature': data['main']['temp'],
        'humidity': data['main']['humidity'],
        'condition': data['weather'][0]['main']
    }


# ---- Feature Categorization ----
def categorize_weather(temp, humidity, condition):
    temp_cat = 'Cold' if temp < 15 else ('Hot' if temp > 28 else 'Moderate')
    humid_cat = 'Low' if humidity < 40 else ('High' if humidity > 70 else 'Medium')
    return temp_cat, humid_cat, condition


def get_time_of_day():
    hour = datetime.now().hour
    if hour < 12:
        return 'Morning'
    elif hour < 17:
        return 'Afternoon'
    elif hour < 21:
        return 'Evening'
    else:
        return 'Night'


# ---- Rule-Based Recommendation Engine ----
def recommend_food(temp_cat, mood, time_of_day, condition):
    if temp_cat == 'Hot' and mood == 'tired':
        return ['Fresh Juice', 'Coconut Water']
    elif temp_cat == 'Hot' and mood == 'happy' and time_of_day == 'Afternoon':
        return ['Cold Lemonade', 'Fruit Salad']
    elif temp_cat == 'Cold' and mood == 'sad' and time_of_day == 'Evening':
        return ['Hot Chocolate', 'Masala Tea']
    elif temp_cat == 'Cold' and mood == 'energetic' and time_of_day == 'Morning':
        return ['Oats', 'Eggs', 'Protein Shake']
    elif temp_cat == 'Moderate' and mood == 'stressed' and time_of_day == 'Night':
        return ['Warm Milk', 'Chamomile Tea']
    elif condition == 'Rain' and mood == 'sad':
        return ['Tomato Soup', 'Pakoras']
    elif mood == 'anxious':
        return ['Green Tea', 'Dark Chocolate', 'Nuts']
    else:
        return ['Balanced Meal', 'Fresh Water']


# ---- Visualization ----
def plot_weather_summary(weather, temp_cat, humid_cat, time_of_day, suggestions):
    fig, axes = plt.subplots(1, 2, figsize=(12, 5))
    fig.suptitle('MoodBite — Weather & Food Recommendation', fontsize=15, fontweight='bold')

    # Bar chart: temp & humidity
    axes[0].bar(
        ['Temperature (°C)', 'Humidity (%)'],
        [weather['temperature'], weather['humidity']],
        color=['#f4a261', '#457b9d'],
        width=0.4
    )
    axes[0].set_title('Current Weather Metrics')
    axes[0].set_ylabel('Value')
    for i, v in enumerate([weather['temperature'], weather['humidity']]):
        axes[0].text(i, v + 0.5, str(v), ha='center', fontweight='bold')

    # Recommendations as text panel
    axes[1].axis('off')
    rec_text = '\n'.join([f'• {item}' for item in suggestions])
    info = (
        f"Condition : {weather['condition']}\n"
        f"Temp Cat  : {temp_cat}\n"
        f"Humidity  : {humid_cat}\n"
        f"Time      : {time_of_day}\n\n"
        f"🍽  MoodBite Recommends:\n{rec_text}"
    )
    axes[1].text(0.1, 0.5, info, transform=axes[1].transAxes,
                 fontsize=12, verticalalignment='center',
                 bbox=dict(boxstyle='round', facecolor='#e9f5db', alpha=0.8))

    plt.tight_layout()
    plt.savefig('moodbite_output.png', dpi=150)
    plt.show()
    print('\n[Chart saved as moodbite_output.png]')


# ---- Main Driver ----
if __name__ == '__main__':
    city = input('Enter city: ').strip()
    mood = input('Enter mood (happy/sad/tired/stressed/anxious/energetic): ').strip().lower()

    API_KEY = 'your_openweathermap_api_key'  # Replace with your key from openweathermap.org

    try:
        weather = fetch_weather(city, API_KEY)
    except requests.exceptions.HTTPError as e:
        print(f'Error fetching weather: {e}')
        exit(1)

    temp_cat, humid_cat, condition = categorize_weather(
        weather['temperature'],
        weather['humidity'],
        weather['condition']
    )
    time_of_day = get_time_of_day()
    suggestions = recommend_food(temp_cat, mood, time_of_day, condition)

    print(f'\nWeather     : {weather}')
    print(f'Temp Cat    : {temp_cat} | Humidity: {humid_cat} | Time: {time_of_day}')
    print(f'Mood        : {mood}')
    print(f'MoodBite Recommends: {suggestions}')

    plot_weather_summary(weather, temp_cat, humid_cat, time_of_day, suggestions)
