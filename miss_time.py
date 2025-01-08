import csv
from datetime import datetime, timedelta

# Указываем путь к файлу
file_path = 'Файл ГНКТ.csv'

# Создаем список для хранения номеров строк с пропуском времени
skipped_lines = []

# Открываем файл с указанной кодировкой и разделителем
with open(file_path, mode='r', encoding='windows-1251') as file:
    reader = csv.reader(file, delimiter=';')

    # Пропускаем заголовок
    next(reader)

    # Инициализируем переменную для хранения времени предыдущей строки
    prev_time = None

    # Проходим по каждой строке файла
    for line_number, row in enumerate(reader, start=2):  # Начинаем с 2, так как заголовок пропущен
        # Берем значение времени из первого столбца
        current_time_str = row[0]

        # Преобразуем строку времени в объект datetime
        current_time = datetime.strptime(current_time_str, '%H:%M:%S')

        # Если предыдущее время существует, проверяем разницу
        if prev_time is not None:
            time_diff = current_time - prev_time
            if time_diff >= timedelta(seconds=2):
                skipped_lines.append(current_time_str)

        # Обновляем предыдущее время
        prev_time = current_time

# Выводим список номеров строк с пропуском времени
print("Номера строк с пропуском времени в 2 секунды или более:")
print(skipped_lines)