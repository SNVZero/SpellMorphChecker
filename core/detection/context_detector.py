import json
from pathlib import Path

from .models import DetectedError
from core.preprocessing.models import TokenInfo


class ContextDetector:

    def __init__(self, confusables_path: str):

        self.confusables = self._load(confusables_path)

    def _load(self, path: str) -> dict:

        path = Path(path)

        if not path.exists():
            raise FileNotFoundError(
                f"Confusables file not found: {path}"
            )

        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)

    def detect(
        self,
        tokens: list[TokenInfo]
    ) -> list[DetectedError]:

        errors = []

        for idx, token in enumerate(tokens):

            if not token.is_alpha:
                continue

            word = token.text.lower()

            if word not in self.confusables:
                continue

            info = self.confusables[word]

            description = info.get(
                "description",
                "Possible contextual confusion."
            )

            errors.append(
                DetectedError(
                    token=token.text,
                    position=idx,
                    start=token.start,
                    end=token.end,
                    error_type="context",
                    confidence=0.60,
                    description=description
                )
            )

        return errors