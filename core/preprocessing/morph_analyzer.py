import pymorphy3


class MorphAnalyzerWrapper:

    def __init__(self):
        self.morph = pymorphy3.MorphAnalyzer()

    def lemma(self, word: str) -> str:

        parsed = self.morph.parse(word)

        if not parsed:
            return word.lower()

        return parsed[0].normal_form

    def pos(self, word: str) -> str:

        parsed = self.morph.parse(word)

        if not parsed:
            return "UNKNOWN"

        pos = parsed[0].tag.POS

        return pos if pos else "UNKNOWN"

    def grammemes(self, word: str) -> set[str]:

        parsed = self.morph.parse(word)

        if not parsed:
            return set()

        return set(parsed[0].tag.grammemes)

    def parse(self, word: str):

        parsed = self.morph.parse(word)

        if not parsed:
            return None

        return parsed[0]