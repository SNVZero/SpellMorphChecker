from difflib import SequenceMatcher

from .models import EvaluationResult
from .metrics import DetectionMetrics, CorrectionMetrics


class Benchmark:
    def __init__(self, corrector):
        self.corrector = corrector

    def _extract_error_positions(self, original: str, corrected: str) -> set[int]:
        """Возвращает индексы слов, которые отличаются в двух текстах."""
        matcher = SequenceMatcher(None, original.split(), corrected.split())
        positions = set()

        for tag, i1, i2, _, _ in matcher.get_opcodes():
            if tag != "equal":
                for i in range(i1, i2):
                    positions.add(i)

        return positions

    def evaluate(self, dataset) -> EvaluationResult:
        tp = 0
        fp = 0
        fn = 0

        correct_corrections = 0
        total_errors = 0

        for sample in dataset:
            # Получаем предсказание от нашего пайплайна
            result = self.corrector.correct(sample.original_text)
            predicted_text = result["corrected_text"]

            # Извлекаем позиции истинных ошибок и предсказанных
            true_errors = self._extract_error_positions(
                sample.original_text,
                sample.corrected_text
            )
            predicted_errors = self._extract_error_positions(
                sample.original_text,
                predicted_text
            )

            # Считаем пересечения множеств для метрик детекции
            tp += len(true_errors & predicted_errors)
            fp += len(predicted_errors - true_errors)
            fn += len(true_errors - predicted_errors)

            total_errors += len(true_errors)

            # Считаем точность исправления (строгое совпадение предложений)
            if predicted_text.strip() == sample.corrected_text.strip():
                correct_corrections += len(true_errors)

        # Рассчитываем итоговые метрики
        precision = DetectionMetrics.precision(tp, fp)
        recall = DetectionMetrics.recall(tp, fn)
        f1 = DetectionMetrics.f1(precision, recall)
        accuracy = CorrectionMetrics.accuracy(correct_corrections, total_errors)

        return EvaluationResult(
            total_samples=len(dataset),
            detection_precision=precision,
            detection_recall=recall,
            detection_f1=f1,
            correction_accuracy=accuracy
        )