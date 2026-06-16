from PyQt6.QtWidgets import QMainWindow, QVBoxLayout, QWidget, QTextEdit, QPushButton
from PyQt6.QtCore import QThread
from PyQt6.QtWidgets import QTabWidget, QSplitter
from app.correction_worker import CorrectionWorker
from app.highlighter import ErrorHighlighter
from app.widgets.correction_preview import CorrectionPreviewDialog
from app.widgets.corrections_table import CorrectionsTable
from app.widgets.evaluation_widget import EvaluationWidget
from app.widgets.statistics_panel import StatisticsPanel
from app.widgets.text_editor import TextEditor


class MainWindow(QMainWindow):
    def __init__(self,corrector):
        super().__init__()
        self.setWindowTitle("Корректор слов")
        self.resize(1000, 700)  # Устанавливаем комфортный размер при запуске
        self.corrector = corrector
        self.highlighter = ErrorHighlighter()
        self.init_ui()

    def init_ui(self):
        self.tabs = QTabWidget()

        # Основная вкладка с редактором
        self.editor_tab = QWidget()
        editor_layout = QVBoxLayout(self.editor_tab)
        self.editor = TextEditor()  # Ваш кастомный редактор
        self.check_button = QPushButton("Проверить текст")
        editor_layout.addWidget(self.editor)
        editor_layout.addWidget(self.check_button)

        # Таблица исправлений (внизу редактора)
        self.corrections_table = CorrectionsTable()
        editor_layout.addWidget(self.corrections_table)

        # Статистика и Evaluation
        self.stats_panel = StatisticsPanel()
        self.eval_widget = EvaluationWidget(self.corrector)

        self.tabs.addTab(self.editor_tab, "Редактор")
        self.tabs.addTab(self.stats_panel, "Статистика")
        self.tabs.addTab(self.eval_widget, "Evaluation")

        self.setCentralWidget(self.tabs)
        self.check_button.clicked.connect(self.start_check)

    def start_check(self):
        # Блокируем кнопку, чтобы нельзя было запустить проверку дважды
        self.check_button.setEnabled(False)
        self.check_button.setText("Проверка...")

        text = self.editor.toPlainText()

        # Создаем поток и воркер
        self.thread = QThread()
        self.worker = CorrectionWorker(self.corrector, text)
        self.worker.moveToThread(self.thread)

        self.thread.started.connect(self.worker.run)

        self.worker.finished.connect(self.handle_results)
        self.worker.finished.connect(self.thread.quit)

        self.worker.finished.connect(self.worker.deleteLater)
        self.thread.finished.connect(self.thread.deleteLater)
        self.thread.start()

    def handle_results(self, result):
        # 1. Всегда возвращаем кнопку в рабочее состояние
        self.check_button.setEnabled(True)
        self.check_button.setText("Проверить текст")

        original = self.editor.toPlainText()
        corrected = result.get("corrected_text", original)
        corrections = result.get("corrections", [])

        # --- ДОБАВИТЬ ЭТОТ ВЫЗОВ ---
        self.stats_panel.update_stats(corrections)
        # ---------------------------

        # 2. Обновляем визуальные элементы
        self.highlighter.highlight(self.editor, corrections)
        self.corrections_table.update_data(corrections)

        # 3. Открываем окно сравнения (если нужно)
        if corrections:
            preview = CorrectionPreviewDialog(original, corrected, self)
            if preview.exec():
                self.editor.blockSignals(True)
                self.editor.setPlainText(corrected)
                self.editor.blockSignals(False)
        else:
            print("Ошибок не найдено.")