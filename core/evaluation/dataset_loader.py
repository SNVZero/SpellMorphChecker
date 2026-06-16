import json

from .models import EvaluationSample


class DatasetLoader:

    def load(self, path: str) -> list[EvaluationSample]:

        with open(path, encoding="utf-8") as f:
            data = json.load(f)

        samples = []

        for item in data:

            samples.append(
                EvaluationSample(
                    original_text=item["original"],
                    corrected_text=item["correct"]
                )
            )

        return samples