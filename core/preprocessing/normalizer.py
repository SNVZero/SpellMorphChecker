import re


class Normalizer:

    YO_PATTERN = re.compile("ё")

    def normalize_word(self, word: str) -> str:
        word = word.lower()

        word = self.YO_PATTERN.sub(
            "е",
            word
        )

        return word

    def normalize_text(self, text: str) -> str:
        text = text.lower()

        text = self.YO_PATTERN.sub(
            "е",
            text
        )

        return text