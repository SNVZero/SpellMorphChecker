import pymorphy3
from typing import List
from symspellpy import SymSpell, Verbosity
import io
from core.preprocessing.models import TokenInfo
from .models import DetectedError


class SymSpellDetector:
    def __init__(self, dictionary_path, max_edit_distance=2):
        self.max_distance = max_edit_distance
        self.morph = pymorphy3.MorphAnalyzer()
        self.symspell = SymSpell(max_dictionary_edit_distance=max_edit_distance)
        with io.open(dictionary_path, "r", encoding="utf-8") as f:
            self.symspell.load_dictionary(f, term_index=0, count_index=1, separator=" ")

    def detect(self, tokens: List[TokenInfo]) -> List[DetectedError]:
        errors = []
        for idx, token in enumerate(tokens):
            if not token.is_alpha: continue

            lemma = self.morph.parse(token.text.lower())[0].normal_form
            suggestions = self.symspell.lookup(lemma, Verbosity.TOP, max_edit_distance=self.max_distance)

            if not suggestions or (suggestions[0].term != lemma and suggestions[0].distance > 0):
                errors.append(DetectedError(
                    token=token.text, position=idx, start=token.start, end=token.end,
                    error_type="typo", confidence=0.85,
                    description=f"Исправление: {suggestions[0].term if suggestions else '?'}"
                ))
        return errors