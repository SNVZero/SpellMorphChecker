from collections import Counter

from PyQt6.QtWidgets import (
    QWidget,
    QLabel,
    QVBoxLayout
)


class StatisticsPanel(QWidget):

    def __init__(self):

        super().__init__()

        layout = QVBoxLayout()

        self.total = QLabel()

        self.spelling = QLabel()

        self.context = QLabel()

        self.agreement = QLabel()

        layout.addWidget(
            self.total
        )

        layout.addWidget(
            self.spelling
        )

        layout.addWidget(
            self.context
        )

        layout.addWidget(
            self.agreement
        )

        self.setLayout(layout)

    def update_stats(
        self,
        corrections
    ):

        counter = Counter(
            c.error_type
            for c in corrections
        )

        self.total.setText(
            f"Всего ошибок: {len(corrections)}"
        )

        self.spelling.setText(
            f"Орфография: {counter['spelling']}"
        )

        self.context.setText(
            f"Контекст: {counter['context']}"
        )

        self.agreement.setText(
            f"Согласование: {counter['agreement']}"
        )