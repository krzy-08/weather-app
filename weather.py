from dotenv import load_dotenv
import requests
import os

load_dotenv()
api_key = os.getenv("API_KEY")


def show_menu():
    print("What would you like to do? \n1. Get the weather for a city \n2. Exit \n")

while True:
    show_menu()
    option = input("Your choice: ")
    if option == "2":
        break
    

    city = input("Enter the city name: ").title()
    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&units=metric&appid={api_key}"
    response = requests.get(url)
    data = response.json()

    if response.status_code == 200:
        print(f"Weather in {city}: {data["main"]["temp"]} °C")
        print(f"Weather description: {data['weather'][0]['description']}")
        print(f"Humidity: {data['main']['humidity']}")
    else:
        print("City not found")