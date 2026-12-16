import sys
import datetime
from PyQt6.QtWidgets import (QApplication, QWidget, QGridLayout, QPushButton,
                            QTextEdit, QListWidget, QLabel, QButtonGroup,
                            QHBoxLayout)
from funcForApp import Functions


QSS = """
QWidget {
    background: #2b1520;
    color: #ffe6f0;
    font-size: 13px;
    font-family: "Segoe UI", "Arial";
}

QLabel {
    color: #ffb6c9;
    font-weight: 600;
}

QPushButton {
    background: #4a2035;
    border: 1px solid #7a3a55;
    border-radius: 8px;
    padding: 6px;
    color: #ffe6f0;
}

QPushButton:hover {
    background: #5e2a42;
}

QPushButton:checked {
    background: #ff6b9d;
    color: #2b1520;
    border: none;
    font-weight: 700;
}

/* Ярко-розовый для выходных и праздников */
QPushButton#holiday {
    background: #ff4d88;
    color: white;
    font-weight: 700;
}

QPushButton#holiday:hover {
    background: #ff6ba3;
}

QPushButton#holiday:checked {
    background: #ff2e75;
    color: white;
}

QPushButton#navButton {
    background: #ff6b9d;
    border: none;
    color: white;
    font-weight: 700;
    min-width: 36px;
    border-radius: 8px;
}

QPushButton#navButton:hover {
    background: #ff8bb5;
}

QPushButton#addButton {
    background: #ff6b9d;
    border: none;
    color: white;
    font-weight: 700;
    padding: 8px 16px;
    border-radius: 8px;
}

QPushButton#addButton:hover {
    background: #ff8bb5;
}

QTextEdit {
    background: #3d1f2e;
    border: 1px solid #7a3a55;
    border-radius: 8px;
    padding: 8px;
    color: #ffe6f0;
}

QTextEdit:focus {
    border: 1px solid #ff6b9d;
}

QListWidget {
    background: #351a28;
    border: 1px solid #7a3a55;
    border-radius: 8px;
    padding: 4px;
    alternate-background-color: #3d1f2e;
}

QListWidget::item {
    padding: 7px;
    border-radius: 4px;
}

QListWidget::item:selected {
    background: #ff6b9d;
    color: white;
}
"""


class MainWindow(QWidget):
    def __init__(self):
        super().__init__()

        self.func = Functions()
        self.grid = QGridLayout()
        self.listWidget = QListWidget()
        self.listWidget.setAlternatingRowColors(True)

        self.lineEdit = QTextEdit()
        self.lineEdit.setPlaceholderText("Напишите задачу...")
        self.lineEdit.setMaximumHeight(70)

        self.pushButton = QPushButton("Добавить задачу")
        self.pushButton.setObjectName("addButton")

        self.buttonGroup = QButtonGroup(self)

        today = datetime.date.today()
        self.current_year = today.year
        self.current_month = today.month

        self.fixed_holidays = {
            (1, 1), (2, 1), (7, 1), (8, 3),
            (1, 5), (9, 5), (3, 7), (7, 11), (25, 12)
        }

        self.radunitsa_dates = {
            2024: (14, 5),
            2025: (29, 4),
            2026: (21, 4),
            2027: (11, 5),
            2028: (25, 4),
            2029: (17, 4),
            2030: (7, 5),
            2031: (29, 4),
            2032: (13, 4),
            2033: (3, 5),
            2034: (25, 4),
            2035: (10, 4),
        }

        self.initUI()

    def initUI(self):
        top_layout = QHBoxLayout()

        self.btn_prev = QPushButton("<-")
        self.btn_next = QPushButton("->")
        self.btn_prev.setObjectName("navButton")
        self.btn_next.setObjectName("navButton")

        self.date_label = QLabel()
        self.date_label.setStyleSheet("font-size: 15px; color: #ffb6c9;")

        self.btn_prev.clicked.connect(self.prev_month)
        self.btn_next.clicked.connect(self.next_month)

        top_layout.addWidget(self.btn_prev)
        top_layout.addStretch()
        top_layout.addWidget(self.date_label)
        top_layout.addStretch()
        top_layout.addWidget(self.btn_next)

        self.grid.addLayout(top_layout, 0, 0, 1, 7)

        for k, name in enumerate(['ПН', 'ВТ', 'СР', 'ЧТ', 'ПТ', 'СБ', 'ВС']):
            label = QLabel(name)
            self.grid.addWidget(label, 1, k)

        self.date_buttons = []

        self.pushButton.clicked.connect(self.add_task)

        self.grid.addWidget(self.listWidget, 9, 0, 2, 7)
        self.grid.addWidget(self.lineEdit, 11, 0, 1, 5)
        self.grid.addWidget(self.pushButton, 11, 5, 1, 2)

        self.setLayout(self.grid)
        self.resize(440, 540)
        self.setWindowTitle("Календарик для принцесс")

        self.draw_calendar()

        self.radunitsa_dates = {
            2024: (14, 5),
            2025: (29, 4),
            2026: (21, 4),
            2027: (11, 5),
            2028: (25, 4),
            2029: (17, 4),
            2030: (7, 5),
            2031: (29, 4),
            2032: (13, 4),
            2033: (3, 5),
            2034: (25, 4),
            2035: (10, 4),
        }
    def is_holiday_or_weekend(self, day, month, year, weekday):
        if weekday >= 5:
            return True

        if (day, month) in self.fixed_holidays:
            return True

        if year in self.radunitsa_dates:
            rad_day, rad_month = self.radunitsa_dates[year]
            if day == rad_day and month == rad_month:
                return True

        return False

    def draw_calendar(self):
        for btn in self.date_buttons:
            self.buttonGroup.removeButton(btn)
            btn.deleteLater()
        self.date_buttons.clear()

        month_names = ["", "Январь", "Февраль", "Март", "Апрель", "Май", "Июнь", "Июль", "Август", "Сентябрь", "Октябрь", "Ноябрь", "Декабрь"]
        self.date_label.setText(f"{month_names[self.current_month]} {self.current_year}")

        first_day = datetime.date(self.current_year, self.current_month, 1)
        start_weekday = first_day.weekday()

        if self.current_month == 12:
            next_month = datetime.date(self.current_year + 1, 1, 1)
        else:
            next_month = datetime.date(self.current_year, self.current_month + 1, 1)
        days_in_month = (next_month - first_day).days

        if self.current_month == 1:
            prev_days = (datetime.date(self.current_year, 1, 1) -
                        datetime.date(self.current_year - 1, 12, 1)).days
        else:
            prev_days = (first_day - datetime.date(self.current_year, self.current_month - 1, 1)).days

        buttonList = []

        for i in range(start_weekday):
            day = prev_days - start_weekday + i + 1
            buttonList.append((day, False))

        for day in range(1, days_in_month + 1):
            buttonList.append((day, True))

        remaining = 42 - len(buttonList)
        for day in range(1, remaining + 1):
            buttonList.append((day, False))

        for i, (day, is_current) in enumerate(buttonList):
            btn = QPushButton(str(day))
            btn.setCheckable(True)

            if is_current:
                date = datetime.date(self.current_year, self.current_month, day)
                weekday = date.weekday()

                if self.is_holiday_or_weekend(day, self.current_month, self.current_year, weekday):
                    btn.setObjectName("holiday")
                else:
                    btn.setObjectName("")
            else:
                btn.setEnabled(False)
                btn.setStyleSheet("color: #666666;")

            self.buttonGroup.addButton(btn)
            self.date_buttons.append(btn)
            self.grid.addWidget(btn, i // 7 + 2, i % 7)

    def prev_month(self):
        self.current_month -= 1
        if self.current_month < 1:
            self.current_month = 12
            self.current_year -= 1
        self.draw_calendar()

    def next_month(self):
        self.current_month += 1
        if self.current_month > 12:
            self.current_month = 1
            self.current_year += 1
        self.draw_calendar()

    def add_task(self):
        self.func.saveTextAndWriteIntoListWidget(
            self.lineEdit,
            self.buttonGroup.checkedButton(),
            self.listWidget
        )


if __name__ == "__main__":
    app = QApplication(sys.argv)
    app.setStyle("Fusion")
    app.setStyleSheet(QSS)

    window = MainWindow()
    window.show()
    sys.exit(app.exec())
