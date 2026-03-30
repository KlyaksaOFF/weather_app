from os import getenv
from dotenv import load_dotenv
import requests
import sys


load_dotenv()
LANG = (getenv("LANG"))
API_KEY = (getenv("API_KEY_WEATHER"))

city = []
if len(sys.argv) > 1:
    city = sys.argv
else:
    print('Передайте аргумент!')

if city:

    r = requests.get(f"https://api.openweathermap.org/data/2.5/weather?q={city[1]}&appid={API_KEY}&units=metric&lang={LANG}")
    data = r.json()
    if r.status_code == 200:
        weather_desc = data['weather'][0]['description']
        temp = data['main']['temp']

        print(f"В городе {city[1]} сейчас: {weather_desc}")
        print(f"Температура: {temp}°C")
    else:
        print(f"Ошибка: {data.get('message', 'Error')}")