import sys
import datetime

from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import (
    QApplication, QButtonGroup, QWidget, QGridLayout,
    QLineEdit, QPushButton, QListWidget, QLabel,
    QHBoxLayout, QSizePolicy,
)

from funcForApp import Functions
from style import QSS

class CalendarApp(QWidget):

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
        self.setWindowTitle("Календарь задач")
        self.setMinimumSize(380, 500)
        self.resize(520, 650)

        for c in range(7):
            self.grid.setColumnStretch(c, 1)

        self.grid.setContentsMargins(12, 12, 12, 12)
        self.grid.setSpacing(5)

        top_bar = QHBoxLayout()
        top_bar.setContentsMargins(0, 0, 0, 0)

        self.leftButton.setObjectName("navButton")
        self.rightButton.setObjectName("navButton")
        self.labelMonthAndYear.setObjectName("monthLabel")
        self.labelMonthAndYear.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.leftButton.setSizePolicy(QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Fixed)
        self.rightButton.setSizePolicy(QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Fixed)
        self.labelMonthAndYear.setSizePolicy(
            QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Fixed
        )

        self.leftButton.clicked.connect(self.goPrev)
        self.rightButton.clicked.connect(self.goNext)
        self.labelMonthAndYear.setText(self.changeMonths(0))

        top_bar.addWidget(self.leftButton)
        top_bar.addStretch(1)
        top_bar.addWidget(self.labelMonthAndYear)
        top_bar.addStretch(1)
        top_bar.addWidget(self.rightButton)

        self.grid.addLayout(top_bar, 0, 0, 1, 7)

        for k, name in enumerate(self.WEEKDAYS):
            lbl = QLabel(name)
            lbl.setObjectName("weekdayLabel")
            lbl.setSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Fixed)
            self.grid.addWidget(lbl, 1, k)

        bottom_bar = QHBoxLayout()
        bottom_bar.setContentsMargins(0, 0, 0, 0)

        self.pushButton.setObjectName("addButton")
        self.pushButton.setMinimumWidth(140)
        self.pushButton.setMinimumHeight(36)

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

   
        self.listWidget.setMinimumHeight(120)
        self.grid.addWidget(self.listWidget, 8, 0, 1, 7)

        self.grid.addLayout(bottom_bar, 9, 0, 1, 7)

        self.grid.setRowStretch(0, 0)
        self.grid.setRowStretch(1, 0)

        for r in range(2, 8):
            self.grid.setRowStretch(r, 1)

        self.grid.setRowStretch(8, 3)
        self.grid.setRowStretch(9, 0)

    def changeMonths(self, i: int) -> str:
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
        for b in self.listButtons:
            self.buttonGroup.removeButton(b)
            b.setParent(None)
            b.deleteLater()
        self.listButtons.clear()

        firstWeekday = datetime.date(self.todayYear, self.todayMonth, 1).weekday()
        prevMonth = self.todayMonth - 1 if self.todayMonth > 1 else 12

        startMonth = list(range(self.MONTH_DICT[prevMonth] - firstWeekday + 1,
                                self.MONTH_DICT[prevMonth] + 1))
        midMonth = list(range(1, self.MONTH_DICT[self.todayMonth] + 1))
        endMonth = list(range(1, 43 - len(startMonth) - len(midMonth)))
        buttonList = startMonth + midMonth + endMonth

        for i, day in enumerate(buttonList):
            dateButton = QPushButton(str(day))
            dateButton.setCheckable(True)
            dateButton.setCursor(Qt.CursorShape.PointingHandCursor)

            dateButton.setSizePolicy(
                QSizePolicy.Policy.Expanding,
                QSizePolicy.Policy.Expanding
            )

            dateButton.clicked.connect(
                lambda: self.func.getInformationFromCsv(
                    self.buttonGroup.checkedButton(), self.listWidget)
            )
            self.buttonGroup.addButton(dateButton)

            if i < firstWeekday or i >= len(startMonth) + len(midMonth):
                dateButton.setEnabled(False)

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
    app = QApplication(sys.argv)
    app.setStyle("Fusion")

    app.setStyleSheet(QSS)

    window = CalendarApp()
    window.show()
    sys.exit(app.exec())


if __name__ == '__main__':
    main()