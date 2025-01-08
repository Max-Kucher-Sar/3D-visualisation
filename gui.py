import sys
import os
import shutil
from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QPushButton, QFileDialog, QLabel, QMessageBox, QTreeWidget, QTreeWidgetItem


class CSVLoaderWidget(QWidget):
    def __init__(self):
        super().__init__()
        self.initUI()

        # Папка проекта для сохранения файлов
        self.project_folder = "project_files"
        if not os.path.exists(self.project_folder):
            os.makedirs(self.project_folder)

        # Словарь для хранения имен файлов в проекте
        self.file_names = {1: None, 2: None, 3: None}

    def initUI(self):
        self.setWindowTitle("Загрузка CSV файлов")
        self.setGeometry(100, 100, 600, 400)

        # Основной layout
        layout = QVBoxLayout()

        # Дерево для отображения загруженных файлов
        self.tree = QTreeWidget(self)
        self.tree.setHeaderLabel("Загруженные файлы")
        layout.addWidget(self.tree)

        # Кнопки для загрузки файлов
        self.load_button1 = QPushButton("Загрузить инклинометрию", self)
        self.load_button1.clicked.connect(lambda: self.load_csv(1))
        layout.addWidget(self.load_button1)

        self.load_button2 = QPushButton("Загрузить ГНКТ", self)
        self.load_button2.clicked.connect(lambda: self.load_csv(2))
        layout.addWidget(self.load_button2)

        self.load_button3 = QPushButton("Загрузить Материнский ствол", self)
        self.load_button3.clicked.connect(lambda: self.load_csv(3))
        layout.addWidget(self.load_button3)

        # Метка для отображения статуса
        self.status_label = QLabel("Файлы не загружены", self)
        layout.addWidget(self.status_label)

        # Кнопка для завершения загрузки
        self.finish_button = QPushButton("Завершить загрузку", self)
        self.finish_button.clicked.connect(self.finish_loading)
        layout.addWidget(self.finish_button)

        self.setLayout(layout)

    def load_csv(self, file_number):
        # Открываем диалог выбора файла
        file_name, _ = QFileDialog.getOpenFileName(self, f"Выберите CSV файл {file_number}", "", "CSV Files (*.csv)")

        if file_name:
            try:
                # Копируем файл в папку проекта
                file_base_name = os.path.basename(file_name)  # Имя файла без пути
                destination_path = os.path.join(self.project_folder, file_base_name)
                shutil.copy(file_name, destination_path)

                # Сохраняем имя файла в словаре
                self.file_names[file_number] = file_base_name

                # Добавляем файл в дерево
                item = QTreeWidgetItem(self.tree)
                item.setText(0, f"Файл {file_number}: {file_base_name}")
                self.tree.addTopLevelItem(item)

                self.status_label.setText(f"Файл {file_number} загружен: {file_base_name}")
            except Exception as e:
                QMessageBox.critical(self, "Ошибка", f"Не удалось загрузить файл: {e}")

    def finish_loading(self):
        # Проверяем, все ли файлы загружены
        if all(self.file_names.values()):
            self.status_label.setText("Все файлы загружены. Данные готовы для обработки.")
            print("Все файлы загружены. Имена файлов:", self.file_names)  # Отладочное сообщение
            for id_file, file_name in self.file_names.items():
                print(id_file, file_name)
        #         Проверить названия файлов
        else:
            QMessageBox.warning(self, "Внимание", "Не все файлы загружены.")


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = CSVLoaderWidget()
    window.show()
    sys.exit(app.exec_())