import requests
import os
from dotenv import load_dotenv


load_dotenv()

API_KEY = os.getenv("HOLIDAY_API_KEY")

HOLIDAY_API_URL = "https://calendarific.com/api/v2/holidays?api_key=u25D7mMuQo2blTKpvsDrSFriHA9WLbj8&country=US&year=2026&language=ru"

def get_holidays(country, year):
    params = {
        "api_key": API_KEY,
        "country": "RU",
        "year": 2026
    }

    response = requests.get(HOLIDAY_API_URL, params=params)

    if response.status_code == 200:
        data = response.json()

        holidays_list = data["response"]["holidays"]

        return holidays_list


def print_holidays(holidays_list):
    for holiday in holidays_list:
        name = holiday["name"]

        description = holiday["description"]

        day = holiday["date"]["datetime"]["day"]

        month_num = holiday["date"]["datetime"]["month"]

        months_ru = ["Января", "Февраля", "Марта", "Апреля", "Мая", "Июня", "Июля", "Августа", "Сентября", "Октября", "Ноября", "Декабря"]

        month_name = months_ru[month_num - 1]

        print(f"Дата: {day} {month_name}")
        print(f"Название праздника: {name}")
        print(f"Описание: {description} \n")

def main():
    holidays = get_holidays(country="RU", year=2026)

    if holidays:
        print_holidays(holidays)

if __name__ == "__main__":
    main()