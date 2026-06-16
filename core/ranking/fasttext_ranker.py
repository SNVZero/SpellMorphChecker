import numpy as np
from .base_ranker import BaseRanker


class FastTextRanker(BaseRanker):
    def __init__(self, model, window_size=2):
        self.model = model
        self.window_size = window_size

    def cosine(self, v1, v2):
        return np.dot(v1, v2) / (np.linalg.norm(v1) * np.linalg.norm(v2) + 1e-9)

    def score(self, sentence: str, original_word: str, candidate: str) -> float:
        words = sentence.lower().split()

        try:
            target_idx = words.index(original_word.lower())
        except ValueError:
            return 0.0

        # Формируем контекст только из соседних слов (ограничиваем окно)
        start_idx = max(0, target_idx - self.window_size)
        end_idx = min(len(words), target_idx + self.window_size + 1)

        context = [
            words[i] for i in range(start_idx, end_idx)
            if i != target_idx
        ]

        if not context:
            return 0.0

        candidate_vec = self.model.get_word_vector(candidate)
        similarities = []

        for word in context:
            vec = self.model.get_word_vector(word)
            similarities.append(self.cosine(candidate_vec, vec))

        # Если слова вообще не из этого контекста, значение может уйти в минус.
        # Ограничиваем нижнюю границу нулем.
        return max(0.0, float(np.mean(similarities)))