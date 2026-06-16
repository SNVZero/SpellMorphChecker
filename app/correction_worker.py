from PyQt6.QtCore import QObject, pyqtSignal
import time


class CorrectionWorker(QObject):
    finished = pyqtSignal(dict)

    def __init__(self, corrector, text):
        super().__init__()
        self.corrector = corrector
        self.text = text

        # app/correction_worker.py

    def run(self):
        try:
            # Ваша логика
            result = self.corrector.correct(self.text)
            self.finished.emit(result)
        except Exception as e:
            print(f"Критическая ошибка в воркере: {e}")
            # Отправляем пустой результат, чтобы UI не завис
            self.finished.emit({
                "original_text": self.text,
                "corrected_text": self.text,
                "corrections": []
            })