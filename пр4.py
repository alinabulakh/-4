import csv
import json
import os
#1
print("=== Задание 1: Запись в animals.csv ===")

with open('animals.csv', 'w', newline='', encoding='utf-8') as file:
    writer = csv.writer(file)
    writer.writerow(['Животное', 'Среда обитания'])
    writer.writerow(['Медведь', 'Лес'])
    writer.writerow(['Дельфин', 'Океан'])
    writer.writerow(['Верблюд', 'Пустыня'])

print("Файл animals.csv успешно создан")
print("Содержимое файла animals.csv:")
with open('animals.csv', 'r', encoding='utf-8') as file:
    print(file.read())

#2
print("\n=== Задание 2: Животные из Леса ===")

try:
    with open('animals.csv', 'r', encoding='utf-8') as file:
        reader = csv.DictReader(file)
        print("Животные, обитающие в Лесу:")
        found = False
        for row in reader:
            if row['Среда обитания'] == 'Лес':
                print(f"- {row['Животное']}")
                found = True
        if not found:
            print("Животных, обитающих в Лесу, не найдено")
except FileNotFoundError:
    print("Файл animals.csv не найден")

#3
print("\n=== Задание 3: Сотрудники старше 30 лет ===")

test_data_csv = [
    ['Имя', 'Возраст', 'Город', 'Должность'],
    ['Иван Петров', '35', 'Москва', 'Разработчик'],
    ['Анна Сидорова', '28', 'Санкт-Петербург', 'Дизайнер'],
    ['Сергей Козлов', '42', 'Казань', 'Менеджер'],
    ['Мария Иванова', 'не указано', 'Екатеринбург', 'Тестировщик'],
    ['Олег Васильев', '55', 'Новосибирск', 'Архитектор'],
    ['Елена Смирнова', '31', 'Краснодар', 'Аналитик'],
    ['Дмитрий Попов', '25', 'Воронеж', 'Стажер'],
    ['Наталья Волкова', '45', 'Ростов-на-Дону', 'Руководитель']
]

with open('csv_file.csv', 'w', newline='', encoding='utf-8') as file:
    writer = csv.writer(file)
    writer.writerows(test_data_csv)

print("Создан тестовый файл csv_file.csv")
print("\nСотрудники старше 30 лет:")

try:
    with open('csv_file.csv', 'r', encoding='utf-8') as file:
        reader = csv.DictReader(file)
        count = 0
        for row in reader:
            try:
                age = int(row['Возраст'])
                if age > 30:
                    print(f"- {row['Имя']} ({age} лет)")
                    count += 1
            except (ValueError, KeyError):
                continue  
        
        if count == 0:
            print("Сотрудников старше 30 лет не найдено")
        else:
            print(f"Найдено сотрудников: {count}")
            
except FileNotFoundError:
    print("Файл csv_file.csv не найден")

#4
print("\n=== Задание 4: Добавление данных из JSON в CSV ===")

# Создание JSON файла
test_data_json = {
    "Имя": "Алексей Соколов",
    "Возраст": 23,
    "Город": "Самара"
}

with open('test_json.json', 'w', encoding='utf-8') as json_file:
    json.dump(test_data_json, json_file, ensure_ascii=False, indent=2)

print("Создан тестовый JSON файл test_json.json")
print("Содержимое test_json.json:")
print(json.dumps(test_data_json, ensure_ascii=False, indent=2))

# Функция для добавления данных из JSON в CSV
def add_employee_from_json(json_filename, csv_filename):
    try:
        # Чтение JSON файла
        with open(json_filename, 'r', encoding='utf-8') as json_file:
            data = json.load(json_file)
        
        employee_data = {
            'Имя': data.get('Имя', 'Неизвестно'),
            'Возраст': data.get('Возраст', ''),
            'Город': data.get('Город', ''),
            'Должность': 'Стажёр',
            'Зарплата': 50000
        }
        
        file_exists = os.path.exists(csv_filename)
    
        with open(csv_filename, 'a', newline='', encoding='utf-8') as csv_file:
            fieldnames = ['Имя', 'Возраст', 'Город', 'Должность', 'Зарплата']
            writer = csv.DictWriter(csv_file, fieldnames=fieldnames)
            
            if not file_exists:
                writer.writeheader()
                print(f"Создан новый файл {csv_filename} с заголовками")
            
            # Добавляем данные сотрудника
            writer.writerow(employee_data)
        
        print(f"Данные успешно добавлены в {csv_filename}")
    
        print(f"\nТекущее содержимое {csv_filename}:")
        with open(csv_filename, 'r', encoding='utf-8') as csv_file:
            content = csv_file.read()
            print(content if content else "(файл пустой)")
        
    except FileNotFoundError:
        print(f"JSON файл {json_filename} не найден")
    except json.JSONDecodeError as e:
        print(f"Ошибка чтения JSON файла {json_filename}: {e}")

if os.path.exists('employees_with_salary.csv'):
    os.remove('employees_with_salary.csv')
    print("Удален старый файл employees_with_salary.csv для демонстрации")

# Добавляем данные из JSON в CSV 
print("\n--- Первое добавление данных ---")
add_employee_from_json('test_json.json', 'employees_with_salary.csv')

# Обновляем JSON для второго сотрудника
test_data_json2 = {
    "Имя": "Екатерина Новикова",
    "Возраст": 24,
    "Город": "Уфа"
}

with open('test_json2.json', 'w', encoding='utf-8') as json_file:
    json.dump(test_data_json2, json_file, ensure_ascii=False, indent=2)

print("\n--- Второе добавление данных ---")
add_employee_from_json('test_json2.json', 'employees_with_salary.csv')

