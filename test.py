import pandas as pd

def process_files(file_paths):
    for file_number, file_path in file_paths.items():
        if file_path:
            df = pd.read_csv(file_path, encoding='windows-1251', sep=';')
            print(f"Обработка файла {file_number}:")
            print(df.head())  # Пример обработки данных