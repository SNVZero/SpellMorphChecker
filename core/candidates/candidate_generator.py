import pymorphy3

from candidates.context_generator import ContextGenerator
from candidates.edit_distance import EditDistanceGenerator
from candidates.symspell_generator import SymSpellGenerator
from core.candidates.models import Candidate


class CandidateGenerator:
    def __init__(self, dictionary_words, dictionary_path, confusables_path):
        self.morph = pymorphy3.MorphAnalyzer()
        self.edit_generator = EditDistanceGenerator(dictionary_words)
        self.symspell_generator = SymSpellGenerator(dictionary_path)
        self.context_generator = ContextGenerator(confusables_path)

    def generate(self, error) -> list[Candidate]:
        word = error.token.lower()
        # Лемматизация
        lemma = self.morph.parse(word)[0].normal_form

        candidates = []

        if error.error_type in ("spelling", "typo"):
            # Ищем кандидатов для леммы
            for cand_word in self.symspell_generator.generate(lemma):
                candidates.append(Candidate(word=cand_word, source="symspell"))

            # Для EditDistance оставляем исходное слово, так как он ищет по буквам
            for cand_word in self.edit_generator.generate(word):
                candidates.append(Candidate(word=cand_word, source="edit_distance"))

        elif error.error_type == "context":
            for cand_word in self.context_generator.generate(word):
                candidates.append(Candidate(word=cand_word, source="context"))

        elif error.error_type == "grammar":
            pass

        unique_candidates = {c.word: c for c in candidates}
        return list(unique_candidates.values())