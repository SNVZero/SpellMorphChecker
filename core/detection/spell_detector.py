from typing import List

from core.preprocessing import TokenInfo

from .models import DetectedError
from .dictionary_manager import DictionaryManager


class SpellDetector:

    def __init__(
        self,
        dictionary: DictionaryManager
    ):

        self.dictionary = dictionary

    def detect(
        self,
        tokens: List[TokenInfo]
    ) -> List[DetectedError]:

        errors = []

        for idx, token in enumerate(tokens):

            if not token.is_alpha:
                continue

            word = token.lemma

            if not self.dictionary.contains(word):

                errors.append(
                    DetectedError(
                        token=token.text,
                        position=idx,
                        start=token.start,
                        end=token.end,
                        error_type="spelling",
                        confidence=0.95
                    )
                )

        return errors