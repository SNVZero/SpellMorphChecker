import json


class ContextGenerator:

    def __init__(
        self,
        confusables_path: str
    ):

        with open(
            confusables_path,
            encoding="utf-8"
        ) as f:

            self.confusables = json.load(f)

    def generate(
        self,
        word: str
    ) -> list[str]:

        word = word.lower()

        if word not in self.confusables:
            return []

        return self.confusables[word].get(
            "alternatives",
            []
        )