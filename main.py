import sys
import os

import os
os.environ["QT_DEVICE_PIXEL_RATIO"] = "0"
os.environ["QT_AUTO_SCREEN_SCALE_FACTOR"] = "1"
os.environ["QT_SCREEN_SCALE_FACTORS"] = "1"
os.environ["QT_SCALE_FACTOR"] = "1"
# И самое главное:
os.environ["QSG_RENDER_LOOP"] = "basic"
from pathlib import Path
from PyQt6.QtWidgets import QApplication

# Импортируем компоненты Core
from core.preprocessing import Preprocessor
from core.detection.detector import Detector
from core.candidates.candidate_generator import CandidateGenerator
from core.ranking.bert_ranker import BertRanker
from core.correction import Corrector
from app.main_window import MainWindow


def main():
    # Настройка путей
    base_dir = Path(__file__).resolve().parent
    data_dir = base_dir / "data"

    dictionary_path = str(data_dir / "dictionary" / "dictionary.txt")
    confusables_path = str(data_dir /"confusables" /"confusables.json")

    print("Инициализация компонентов (это может занять время)...")

    # 1. Загружаем модель BERT ОДИН РАЗ в главном потоке

    # В main.py
    try:
        # Принудительно ставим CPU, если на GPU приложение падает
        bert_ranker = BertRanker(model_name="DeepPavlov/rubert-base-cased", device="cpu")
    except Exception as e:
        print(f"Критическая ошибка инициализации BERT: {e}")

        # 2. Инициализируем остальные компоненты
    preprocessor = Preprocessor()
    detector = Detector(dictionary_path, confusables_path)
    candidate_generator = CandidateGenerator(
        dictionary_words=set(),
        dictionary_path=dictionary_path,
        confusables_path=confusables_path
    )

    # 3. Собираем Корректор
    corrector = Corrector(
        preprocessor=preprocessor,
        detector=detector,
        candidate_generator=candidate_generator,
        ranker=bert_ranker
    )

    # 4. Запуск UI
    app = QApplication(sys.argv)
    window = MainWindow(corrector)
    window.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()