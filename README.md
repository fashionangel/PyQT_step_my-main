# PyQT_step_by_step

<h1 align="center">🧩 PyQt6 — базовые виджеты</h1>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/PyQt6-6.x-41CD52?logo=qt&logoColor=white" alt="PyQt6">
  <img src="https://img.shields.io/badge/Чтение-20%20минут-blue" alt="Time">
</p>

<p align="center">
  Короткий практический гайд: 13 виджетов, которые закрывают 90 % задач.<br>
  Каждый — с картинкой, рабочим кодом и таблицей «что умеет».
</p>

---

## 📑 Содержание

1. [Установка и импорты](#1-установка-и-первое-окно)
2. [Исходный код и архитектура](#2-графический-интерфейс)
3. [Вспомогательный файл](#3-вспомагательный-файл)
---

## 1. Установка и первое окно

```bash
pip install PyQt6, sys, datetime, pandas
```

```python
from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import (
    QApplication, QButtonGroup, QWidget, QGridLayout,
    QLineEdit, QPushButton, QListWidget, QLabel,
    QHBoxLayout, QSizePolicy,
)

# Импорт собственных модулей
from funcForApp import Functions
from style import QSS
```
---

## 2. Файл neCalendarr.py(Графический интерфейс)

<p>Отвечает за отрисовку окна, сетки календаря и обработку нажатий пользователя.</p>

```python

class CalendarApp(QWidget):
    # Словарь дней в месяцах. 0 используется для декабря предыдущего года при расчетах
    MONTH_DICT = {
        0: 31, 1: 31, 2: 28, 3: 31, 4: 30, 5: 31,
        6: 30, 7: 31, 8: 31, 9: 30, 10: 31, 11: 30, 12: 31,
    }
    MONTH_NAMES = [
        'Декабрь', 'Январь', 'Февраль', 'Март', 'Апрель', 'Май',
        'Июнь', 'Июль', 'Август', 'Сентябрь', 'Октябрь', 'Ноябрь', 'Декабрь',
    ]
    WEEKDAYS = ['ПН', 'ВТ', 'СР', 'ЧТ', 'ПТ', 'СБ', 'ВС']

    def __init__(self):
        super().__init__()
        self.func = Functions() 

        today = datetime.date.today()
        self.todayMonth = today.month
        self.todayYear = today.year

        # Виджеты и кнопочки добавление текста на кнопочках)
        self.grid = QGridLayout(self)
        self.listWidget = QListWidget()
        self.lineEdit = QLineEdit()
        self.pushButton = QPushButton('Добавить задачу')
        self.leftButton = QPushButton('<')
        self.rightButton = QPushButton('>')
        self.labelMonthAndYear = QLabel()

        self.buttonGroup = QButtonGroup(self) 
        self.listButtons = []

        self._setup_ui()
        self.buildCalendar()

    def _setup_ui(self):
        # Настройка макета и стилей 
        self.setWindowTitle("Календарь задач")
        self.setMinimumSize(380, 500)
        self.resize(520, 650)

        for c in range(7):
            self.grid.setColumnStretch(c, 1)
        self.grid.setContentsMargins(12, 12, 12, 12)
        self.grid.setSpacing(5)

        # Верхняя панель (навигация по месяцам)
        top_bar = QHBoxLayout()
        self.leftButton.setObjectName("navButton")
        self.rightButton.setObjectName("navButton")
        self.labelMonthAndYear.setObjectName("monthLabel")
        self.labelMonthAndYear.setAlignment(Qt.AlignmentFlag.AlignCenter)
        
        self.leftButton.clicked.connect(self.goPrev)
        self.rightButton.clicked.connect(self.goNext)
        self.labelMonthAndYear.setText(self.changeMonths(0))

        top_bar.addWidget(self.leftButton)
        top_bar.addStretch(1)
        top_bar.addWidget(self.labelMonthAndYear)
        top_bar.addStretch(1)
        top_bar.addWidget(self.rightButton)
        self.grid.addLayout(top_bar, 0, 0, 1, 7)

        # Заголовки дней недели
        for k, name in enumerate(self.WEEKDAYS):
            lbl = QLabel(name)
            lbl.setObjectName("weekdayLabel")
            self.grid.addWidget(lbl, 1, k)

        # Нижняя панель (ввод задач)
        bottom_bar = QHBoxLayout()
        self.pushButton.setObjectName("addButton")
        self.pushButton.clicked.connect(
            lambda: self.func.saveTextAndWriteIntoListWidget(
                self.lineEdit, self.buttonGroup.checkedButton())
        )
        self.pushButton.clicked.connect(
            lambda: self.func.getInformationFromCsv(
                self.buttonGroup.checkedButton(), self.listWidget)
        )
        bottom_bar.addWidget(self.lineEdit, 4)
        bottom_bar.addWidget(self.pushButton, 1)
        self.grid.addLayout(bottom_bar, 9, 0, 1, 7)

        self.grid.addWidget(self.listWidget, 8, 0, 1, 7)
        
        # Растяжение строк для красивого отображения
        for r in range(2, 8):
            self.grid.setRowStretch(r, 1)
        self.grid.setRowStretch(8, 3)

    def changeMonths(self, i: int) -> str:
        # Переключения месяцев 
        self.todayMonth += i
        if self.todayMonth > 12:
            self.todayYear += 1
            self.todayMonth -= 12
        elif self.todayMonth < 1:
            self.todayYear -= 1
            self.todayMonth += 12

        self.func.set_current_date(self.todayYear, self.todayMonth)
        return f'{self.MONTH_NAMES[self.todayMonth % 12]}, {self.todayYear}'

    def buildCalendar(self):
        # Сетки календаря и очистка старых кнопок
        for b in self.listButtons:
            self.buttonGroup.removeButton(b)
            b.setParent(None)
            b.deleteLater()
        self.listButtons.clear()

        firstWeekday = datetime.date(self.todayYear, self.todayMonth, 1).weekday()
        prevMonth = self.todayMonth - 1 if self.todayMonth > 1 else 12

        # Формируем список из 42 дней (хвост прошлого + текущий + начало следующего)
        startMonth = list(range(self.MONTH_DICT[prevMonth] - firstWeekday + 1, self.MONTH_DICT[prevMonth] + 1))
        midMonth = list(range(1, self.MONTH_DICT[self.todayMonth] + 1))
        endMonth = list(range(1, 43 - len(startMonth) - len(midMonth)))
        buttonList = startMonth + midMonth + endMonth

        for i, day in enumerate(buttonList):
            dateButton = QPushButton(str(day))
            dateButton.setCheckable(True)
            dateButton.setCursor(Qt.CursorShape.PointingHandCursor)
            dateButton.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Expanding)

            # При клике загружаем задачи для этой даты
            dateButton.clicked.connect(
                lambda: self.func.getInformationFromCsv(
                    self.buttonGroup.checkedButton(), self.listWidget)
            )
            self.buttonGroup.addButton(dateButton)

            # Визуально отключаем дни, не относящиеся к текущему месяцу
            if i < firstWeekday or i >= len(startMonth) + len(midMonth):
                dateButton.setEnabled(False)

            # Помечаем выходные для стилизации через QSS
            if i % 7 in (5, 6):
                dateButton.setProperty("weekend", True)

            self.grid.addWidget(dateButton, i // 7 + 2, i % 7)
            self.listButtons.append(dateButton)

    def goPrev(self):
        self.labelMonthAndYear.setText(self.changeMonths(-1))
        self.listWidget.clear()
        self.buildCalendar()

    def goNext(self):
        self.labelMonthAndYear.setText(self.changeMonths(1))
        self.listWidget.clear()
        self.buildCalendar()


def main():
    # Точка входа в приложение 
    app = QApplication(sys.argv)
    app.setStyle("Fusion")
    app.setStyleSheet(QSS) # Применение глобальных стилей

    window = CalendarApp()
    window.show()
    sys.exit(app.exec())

if __name__ == '__main__':
    main()

```
---

## 3. Файл funcForApp.py(Работа с данными)

<p>Отвечает за чтение, запись и фильтрацию данных в CSV-файле с помощью библиотеки pandas.
</p>

```python
import os
import datetime
import pandas as pd
from PyQt6.QtWidgets import QLineEdit, QListWidget, QAbstractButton

class Functions:
    CSV_PATH = 'dateText.csv'

    def __init__(self):
        today = datetime.date.today()
        self.todayMonth = today.month
        self.todayYear = today.year

    def set_current_date(self, year: int, month: int) -> None:
        # Синхронизация даты(обновляет год и месяц при переключении календаря в GUI)
        self.todayYear = year
        self.todayMonth = month

    def _date_key(self, dateButton: QAbstractButton) -> str:
        # Преобразует день с кнопки и текущий год/месяц в формат YYYY-MM-DD
        day = int(dateButton.text())
        return f"{self.todayYear:04d}-{self.todayMonth:02d}-{day:02d}"

    def saveTextAndWriteIntoListWidget(self, inputText: QLineEdit, dateButton: QAbstractButton) -> None:
        #Сохранение в CSV
        if dateButton is None:
            return
        text = inputText.text().strip()
        if not text:
            return

        # Создаем DataFrame с одной строкой данных
        row = pd.DataFrame({'Date': [self._date_key(dateButton)], 'Text': [text]})
        
        # Дозаписываем в файл. Если файла нет, создаем его с заголовками 
        row.to_csv(
            self.CSV_PATH,
            mode='a', sep=',', index=False,
            header=not os.path.isfile(self.CSV_PATH),
        )
        inputText.clear() # Очищаем поле ввода после сохранения

    def getInformationFromCsv(self, dateButton: QAbstractButton, listWidget: QListWidget) -> None:
        #Чтение и отображение задач
        listWidget.clear()
        if dateButton is None or not os.path.isfile(self.CSV_PATH):
            return
        #Попыточка
        try:
            # Читаем весь CSV
            df = pd.read_csv(self.CSV_PATH, dtype={'Date': str})
            key = self._date_key(dateButton)
            
            # Фильтруем строки по совпадению даты и добавляем в список
            for text in df.loc[df['Date'] == key, 'Text']:
                listWidget.addItem(str(text))
        #Ловим ошибочку
        except Exception as e:
            print(f"getInformationFromCsv: {e}")
```