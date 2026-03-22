import requests
from bs4 import BeautifulSoup
import csv
import json

url = "https://www.scrapethissite.com/pages/simple/"
response = requests.get(url)
soup = BeautifulSoup(response.text, "lxml")

data = []

with open ("countries.csv", "w", encoding="utf-8", newline="") as file:
   #Запись в CSV
    writer = csv.writer(file, delimiter=";")
    writer.writerow(["Страна", "Столица", "Население", "Территория"])
    countries = soup.find_all("div", class_ = "col-md-4 country")

    for country in countries:
    #Название страны
        name = country.find("h3", class_ = "country-name").text.strip()

    #Информация о стране
        info = country.find("div", class_ = "country-info")
    #=================================================================
        capital = info.find("span", class_ = "country-capital").text
        population = int(info.find("span", class_ = "country-population").text.replace(",", ""))
        area = float(info.find("span", class_ = "country-area").text.replace(",", ""))
    #=================================================================
        writer.writerow([name, capital, population, area])

        #Подготовка списка словарей для записи в JSON
        country_dict = {
        "name": name,
        "capital": capital,
        "population": population,
        "area": area
        }
        data.append(country_dict)
   
with open ("countries.json", "w", encoding="utf-8") as file:
    #Запись в JSON
    json.dump(data, file, indent=4,ensure_ascii=False)
    
