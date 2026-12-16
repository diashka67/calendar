import os
import pandas as pd
from PyQt6.QtWidgets import QTextEdit, QAbstractButton, QListWidget, QListWidgetItem


class Functions:
    def saveTextAndWriteIntoListWidget(self, inputText: QTextEdit,
                                    dateButton: QAbstractButton,
                                    listWidget: QListWidget):
        if dateButton is None:
            print("Выберите дату!")
            return

        text = inputText.toPlainText().strip()
        if not text:
            print("Нет текста задачи")
            return

        date = dateButton.text()

        item = QListWidgetItem(f"{date}: {text}")
        listWidget.addItem(item)

        df = pd.DataFrame({'Date': [date], 'Text': [text]})
        df.to_csv('dateText.csv', index=False, mode="a", sep=",", header=not os.path.isfile("dateText.csv"))

        inputText.clear()
        print(f"{date} — {text}")
