import csv
from collections import defaultdict

# Указываем путь к файлу
file_path = 'Файл ГНКТ.csv'

# Создаем словарь для подсчета повторений времени
time_count = defaultdict(int)

# Открываем файл с указанной кодировкой и разделителем
with open(file_path, mode='r', encoding='windows-1251') as file:
    reader = csv.reader(file, delimiter=';')

    # Пропускаем заголовок
    next(reader)

    # Проходим по каждой строке файла
    for row in reader:
        # Берем значение времени из первого столбца
        time = row[0]
        # Увеличиваем счетчик для данного времени
        time_count[time] += 1

# Фильтруем словарь, оставляя только времена, которые повторяются 2 и более раз
filtered_time_count = {time: count for time, count in time_count.items() if count >= 2}

# Выводим отфильтрованный словарь
print("Время и количество повторений (2 и более раз):")
for time, count in filtered_time_count.items():
    print(f"{time}: {count} раз(а)")