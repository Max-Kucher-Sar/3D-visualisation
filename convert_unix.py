from datetime import datetime

timestamp = 1577285263
date_time = datetime.utcfromtimestamp(timestamp)  # Преобразование в UTC
print("Дата и время (UTC):", date_time)