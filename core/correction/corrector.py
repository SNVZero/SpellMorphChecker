from typing import Any

from core.preprocessing import Preprocessor
from core.detection import Detector
from core.candidates import CandidateGenerator
from core.ranking import Ranker

from .models import AppliedCorrection


class Corrector:

    def __init__(
        self,
        preprocessor: Preprocessor,
        detector: Detector,
        candidate_generator: CandidateGenerator,
        ranker: Ranker,
        min_confidence: float = 0.01
    ):
        self.preprocessor = preprocessor
        self.detector = detector
        self.generator = candidate_generator
        self.ranker = ranker
        self.min_confidence = min_confidence

    def correct(self, text: str) -> dict[str, Any]:
        """
        Исправляет ошибки, используя ранжировщик, который возвращает
        согласованную форму слова и уровень уверенности.
        """
        if not text.strip():
            return {
                "original_text": text,
                "corrected_text": text,
                "corrections": []
            }

        tokens = self.preprocessor.process(text)
        errors = self.detector.detect(tokens)

        corrections: list[AppliedCorrection] = []
        applied_spans = []

        for error in errors:
            if any(start < error.end and end > error.start for start, end in applied_spans):
                continue

            candidates = self.generator.generate(error)
            if not candidates:
                continue

            # Ранжировщик теперь возвращает данные в формате:
            # [((candidate_obj, согласованное_слово), score), ...]
            ranked_candidates = self.ranker.rank(text, error, candidates)

            if not ranked_candidates:
                continue

            # Извлекаем данные из структуры, которую мы обновили в BertRanker
            (best_candidate_obj, best_word), confidence = ranked_candidates[0]

            if confidence >= self.min_confidence:
                corrections.append(
                    AppliedCorrection(
                        original=error.token,
                        corrected=best_word, # Теперь это уже просклоненное слово
                        start=error.start,
                        end=error.end,
                        error_type=error.error_type,
                        confidence=confidence
                    )
                )
                applied_spans.append((error.start, error.end))

        return {
            "original_text": text,
            "corrected_text": self._apply_corrections(text, corrections),
            "corrections": corrections
        }

    def suggest(self, text: str) -> list[dict]:
        """
        Возвращает список всех найденных ошибок и вариантов их исправления.
        """
        tokens = self.preprocessor.process(text)
        errors = self.detector.detect(tokens)
        suggestions = []

        for error in errors:
            candidates = self.generator.generate(error)
            if not candidates:
                continue

            # Передаем объект error для работы с индексами
            ranked = self.ranker.rank(text, error, candidates)

            suggestions.append({
                "error": error,
                "candidates": ranked
            })

        return suggestions

    def _apply_corrections(
        self,
        text: str,
        corrections: list[AppliedCorrection]
    ) -> str:
        if not corrections:
            return text

        corrected_text = text

        # Сортировка от конца к началу, чтобы индексы не сдвигались
        corrections.sort(key=lambda x: x.start, reverse=True)

        for correction in corrections:
            corrected_text = (
                corrected_text[:correction.start]
                + correction.corrected
                + corrected_text[correction.end:]
            )

        return corrected_text