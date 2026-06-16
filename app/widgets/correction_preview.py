from PyQt6.QtWidgets import QDialog, QVBoxLayout, QHBoxLayout, QTextEdit, QPushButton, QLabel
import difflib


class CorrectionPreviewDialog(QDialog):
    def __init__(self, original, corrected, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Сравнение текста")
        self.resize(900, 500)

        layout = QVBoxLayout()
        diff_layout = QHBoxLayout()

        # Левое окно: Оригинал
        left_layout = QVBoxLayout()
        left_layout.addWidget(QLabel("<b>Оригинал:</b>"))
        self.orig_edit = QTextEdit()
        self.orig_edit.setPlainText(original)
        self.orig_edit.setReadOnly(True)
        left_layout.addWidget(self.orig_edit)

        # Правое окно: Исправленный (с подсветкой)
        right_layout = QVBoxLayout()
        right_layout.addWidget(QLabel("<b>Исправленный:</b>"))
        self.corr_edit = QTextEdit()
        self.corr_edit.setHtml(self.generate_diff(original, corrected))
        self.corr_edit.setReadOnly(True)
        right_layout.addWidget(self.corr_edit)

        diff_layout.addLayout(left_layout)
        diff_layout.addLayout(right_layout)
        layout.addLayout(diff_layout)

        self.btn_apply = QPushButton("Применить исправления")
        self.btn_apply.clicked.connect(self.accept)
        layout.addWidget(self.btn_apply)

        self.setLayout(layout)

    def generate_diff(self, original, corrected):
        orig_words = original.split()
        corr_words = corrected.split()

        # Используем Diff для поиска изменений
        diff = difflib.ndiff(orig_words, corr_words)
        result = []

        for word in diff:
            if word.startswith('  '):  # Одинаковые слова
                result.append(word[2:])
            elif word.startswith('+ '):  # Добавленные/исправленные
                # Ярко-зеленая подсветка для исправленных слов
                result.append(
                    f'<span style="background-color: #90EE90; color: black; font-weight: bold;">{word[2:]}</span>')
            elif word.startswith('- '):  # Удаленные слова (можно скрыть или зачеркнуть)
                continue

        return " ".join(result)