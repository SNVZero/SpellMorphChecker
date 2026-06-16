from PyQt6.QtWidgets import QTableWidget, QTableWidgetItem

class CorrectionsTable(QTableWidget):
    def __init__(self):
        super().__init__(0, 4)
        self.setHorizontalHeaderLabels(["Ошибка", "Исправление", "Тип", "Уверенность"])

    def update_data(self, corrections):
        self.setRowCount(len(corrections))
        for row, corr in enumerate(corrections):
            self.setItem(row, 0, QTableWidgetItem(str(corr.original)))
            self.setItem(row, 1, QTableWidgetItem(str(corr.corrected)))
            self.setItem(row, 2, QTableWidgetItem(str(corr.error_type)))
            self.setItem(row, 3, QTableWidgetItem(f"{ 1 - corr.confidence:.2f}"))
            # Используем start как позицию
            self.setItem(row, 4, QTableWidgetItem(str(corr.start)))