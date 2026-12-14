import sys
import datetime
import os
import csv
from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import (QApplication, QWidget, QGridLayout, QPushButton, 
                             QLabel, QLineEdit, QListWidget, QButtonGroup)

class CalendarApp(QWidget):
    def __init__(self):
        super().__init__()
        self.resize(400, 400)
        
        self.today_day = datetime.date.today().day
        self.today_month = datetime.date.today().month
        self.today_year = datetime.date.today().year
        self.today = datetime.date(self.today_year, self.today_month, 1).weekday()
        
        self.month_dict = {1: 31, 2: 28, 3: 31, 4: 30, 5: 31, 6: 30, 7: 31, 8: 31, 9: 30, 10: 31, 11: 30, 12: 31}
        self.list_months = ['Январь', 'Февраль', 'Март', 'Апрель', 'Май', 'Июнь', 'Июль', 'Август', 'Сентябрь', 'Октябрь', 'Ноябрь', 'Декабрь']
        self.label_list = ['ПН', 'ВТ', 'СР', 'ЧТ', 'ПТ', 'СБ', 'ВС']
        
        self.current_month = self.today_month
        self.current_year = self.today_year
        
        self.grid = QGridLayout()
        self.list_widget = QListWidget()
        self.line_edit = QLineEdit()
        self.push_button = QPushButton("Добавить задачу")
        self.left_button = QPushButton("<")
        self.right_button = QPushButton(">")
        self.label_month_and_year = QLabel()
        self.button_group = QButtonGroup(self)
        self.selected_button = None
        
        self.setup_ui()
        self.update_calendar()

    def setup_ui(self):
        self.grid.addWidget(self.left_button, 0, 0) 
        self.grid.addWidget(self.label_month_and_year, 0, 3) 
        self.grid.addWidget(self.right_button, 0, 6) 
        
        for k in range(len(self.label_list)): 
            label_date = QLabel(self.label_list[k])
            label_date.setAlignment(Qt.AlignmentFlag.AlignCenter)
            self.grid.addWidget(label_date, 1, k)
            
        self.grid.addWidget(self.list_widget, 8, 0, 3, 7)
        self.grid.addWidget(self.line_edit, 11, 0, 1, 5)
        self.grid.addWidget(self.push_button, 11, 5, 1, 2)
        
        self.setLayout(self.grid)
        
        self.left_button.clicked.connect(lambda: self.change_months(-1))
        self.right_button.clicked.connect(lambda: self.change_months(1))
        self.push_button.clicked.connect(self.save_text_and_write)
        self.push_button.clicked.connect(self.get_information_from_csv)

    def change_months(self, offset):
        self.current_month += offset
        if self.current_month > 12:
            self.current_month = 1
            self.current_year += 1
        elif self.current_month < 1:
            self.current_month = 12
            self.current_year -= 1
        self.update_calendar()

    def update_calendar(self):
        self.label_month_and_year.setText(f"{self.list_months[self.current_month - 1]}, {self.current_year}")
        
        for btn in self.button_group.buttons():
            btn.deleteLater()
        self.button_group = QButtonGroup(self)
        self.list_widget.clear()
        
        prev_month = self.current_month - 1 if self.current_month > 1 else 12
        start_month = [i for i in range(self.month_dict.get(prev_month) - self.today + 1, self.month_dict.get(prev_month) + 1)]
        mid_month = [i for i in range(1, self.month_dict.get(self.current_month) + 1)]
        end_month = [i for i in range(1, 43 - len(start_month) - len(mid_month))]
        
        button_list = start_month + mid_month + end_month
        
        for i in range(len(button_list)):
            date_button = QPushButton(str(button_list[i]))
            date_button.setCheckable(True)
            date_button.clicked.connect(lambda checked, btn=date_button: self.get_information_from_csv(btn))
            self.button_group.addButton(date_button)
            
            if i < self.today or i >= len(start_month) + len(mid_month):
                date_button.setEnabled(False)
                
            self.grid.addWidget(date_button, i // 7 + 2, i % 7)

    def save_text_and_write(self):
        checked_btn = self.button_group.checkedButton()
        if not checked_btn:
            return
        text = self.line_edit.text()
        date = checked_btn.text()
        date_str = f"{date}.{self.current_month}.{self.current_year}"
        
        file_exists = os.path.isfile("dateText.csv")
        with open("dateText.csv", mode="a", encoding="utf-8", newline="") as f:
            writer = csv.writer(f)
            if not file_exists:
                writer.writerow(["Date", "Text"])
            writer.writerow([date_str, text])
        self.line_edit.clear()

    def get_information_from_csv(self, date_button=None):
        if date_button:
            self.selected_button = date_button
        if not self.selected_button:
            return
            
        self.list_widget.clear()
        date = self.selected_button.text()
        date_str = f"{date}.{self.current_month}.{self.current_year}"
        
        if not os.path.isfile("dateText.csv"):
            return
            
        try:
            with open("dateText.csv", mode="r", encoding="utf-8") as f:
                reader = csv.DictReader(f)
                for row in reader:
                    if row["Date"] == date_str:
                        self.list_widget.addItem(row["Text"])
        except Exception:
            pass

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = CalendarApp()
    window.show()
    sys.exit(app.exec())
