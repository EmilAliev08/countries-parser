# Парсер стран мира

Скрипт на Python, который собирает данные о 250 странах с сайта scrapethissite.com (https://www.scrapethissite.com/pages/simple/)

## Установка и запуск

### Установи библиотеки:
```bash
pip install requests beautifulsoup4
```
### Запусти скрипт:
```bash
python scrapethissite_parsing.py
```
### Результат
```
countries.csv — для Excel
countries.json — для API
```

## 📊 Что собирается

    Название страны 
    Столица
    Население
    Площадь (км²)
### Пример данных (JSON)
```json
{
    "name": "Russia",
    "capital": "Moscow",
    "population": 140702000,
    "area": 17100000.0
}
```

## Пример вывода (CSV)

Файл `countries.csv` выглядит так 

![Результат в CSV](screenshot.png)

```
Страна;Столица;Население;Территория
Andorra;Andorra la Vella;84000;468.0
United Arab Emirates;Abu Dhabi;4975593;82880.0
Afghanistan;Kabul;29121286;647500.0
Antigua and Barbuda;St. John's;86754;443.0
```
## Используемые технологии

- `requests` — загрузка HTML страницы
- `BeautifulSoup` — парсинг HTML
- `csv` — сохранение данных в CSV
- `json` — сохранение данных в JSON
  