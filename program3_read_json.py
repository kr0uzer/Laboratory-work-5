# program3_read_json.py
import json

try:
    # Відкриваємо файл для читання ('r') з правильним кодуванням
    with open('data.json', 'r', encoding='utf-8') as json_file:
        # Завантажуємо дані з файлу в Python-об'єкт (словник)
        data_from_file = json.load(json_file)

    # Виводимо дані в консоль
    print("Дані, успішно прочитані з файлу 'data.json':")
    for lastname, info in data_from_file.items():
        print(f"  - {lastname} {info[0]} {info[1]}, {info[2]} року народження.")

except FileNotFoundError:
    print("Помилка: Файл 'data.json' не знайдено. Спочатку запустіть program2_write_json.py.")
except json.JSONDecodeError:
    print("Помилка: Файл 'data.json' пошкоджено або має неправильний формат.")