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
        """Синхронизация с календарём при перелистывании месяцев."""
        self.todayYear = year
        self.todayMonth = month

    def _date_key(self, dateButton: QAbstractButton) -> str:
        day = int(dateButton.text())
        return f"{self.todayYear:04d}-{self.todayMonth:02d}-{day:02d}"

    def saveTextAndWriteIntoListWidget(self,
                                       inputText: QLineEdit,
                                       dateButton: QAbstractButton) -> None:
        if dateButton is None:
            return
        text = inputText.text().strip()
        if not text:
            return

        row = pd.DataFrame({'Date': [self._date_key(dateButton)],
                            'Text': [text]})
        row.to_csv(
            self.CSV_PATH,
            mode='a', sep=',', index=False,
            header=not os.path.isfile(self.CSV_PATH),
        )
        inputText.clear()

    def getInformationFromCsv(self,
                              dateButton: QAbstractButton,
                              listWidget: QListWidget) -> None:
        listWidget.clear()
        if dateButton is None or not os.path.isfile(self.CSV_PATH):
            return

        try:
            df = pd.read_csv(self.CSV_PATH, dtype={'Date': str})
            key = self._date_key(dateButton)
            for text in df.loc[df['Date'] == key, 'Text']:
                listWidget.addItem(str(text))
        except Exception as e:
            print(f"getInformationFromCsv: {e}")