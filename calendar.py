import sys
import datetime
from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import (QApplication, QWidget, QVBoxLayout, QHBoxLayout,
                             QLineEdit, QPushButton, QListWidget, QListWidgetItem,
                             QProgressBar, QLabel, QMessageBox, QGridLayout)


app = QApplication(sys.argv)
root = QWidget()
grid = QGridLayout()
today = datetime.date.today().replace(day=1).weekday()
todayMonth = datetime.date.today().month
todayYear = datetime.date.today().year
monthDict = {1: 31, 2: 28, 3: 31, 4: 30, 5: 31, 6: 30, 7: 31, 8: 31, 9: 30, 10: 31, 11: 30, 12: 31}

startMonth = [monthDict.get(todayMonth - 1) for _ in range(0, today)]
midMonth = [i for i in range(1, monthDict.get(todayMonth) + 1)]
endMonth = [i for i in range(1, 43 -  len(startMonth) - len(midMonth))]

buttonList =startMonth + midMonth + endMonth
print(buttonList)


def create_todo(title):
    window = QWidget()
    window.setWindowTitle("Список дел: " + title)
    window.resize(480, 430)

    layout = QVBoxLayout(window)

    row = QHBoxLayout()
    edit = QLineEdit()
    edit.setPlaceholderText("Новая задача…")
    addButton = QPushButton("Добавить")
    row.addWidget(edit)
    row.addWidget(addButton)
    layout.addLayout(row)

    taskList = QListWidget()
    layout.addWidget(taskList)

    bar = QProgressBar()
    layout.addWidget(bar)

    bottom = QHBoxLayout()
    info = QLabel()
    delButton = QPushButton("Удалить выбранную")
    bottom.addWidget(info)
    bottom.addStretch()
    bottom.addWidget(delButton)
    layout.addLayout(bottom)

    def update_stats():
        total = taskList.count()
        done = sum(taskList.item(i).checkState() == Qt.CheckState.Checked for i in range(total))
        bar.setValue(int(done / total * 100) if total else 0)
        info.setText(f"Готово {done} из {total}")

    def add_task():
        item = QListWidgetItem(edit.text())
        item.setCheckState(Qt.CheckState.Unchecked)
        taskList.addItem(item)
        edit.clear()
        update_stats()

    def remove_task():
        taskList.takeItem(taskList.currentRow())
        update_stats()

    addButton.clicked.connect(add_task)
    edit.returnPressed.connect(add_task)
    delButton.clicked.connect(remove_task)
    taskList.itemChanged.connect(update_stats)
    update_stats()

    return window


for i in range(0, len(buttonList)):
    dateButton = QPushButton(str(buttonList[i]))
    grid.addWidget(dateButton, i // 7, i % 7)
    todo = create_todo(str(buttonList[i]))
    dateButton.clicked.connect(lambda _, w=todo: w.show())

    
root.setLayout(grid)
root.show()

sys.exit(app.exec())
