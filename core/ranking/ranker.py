from .models import RankedCandidate


class Ranker:
    def __init__(
            self,
            ngram_ranker,
            fasttext_ranker,
            bert_ranker,
            ngram_weight=0.2,
            fasttext_weight=0.3,
            bert_weight=0.5
    ):
        self.ngram = ngram_ranker
        self.fasttext = fasttext_ranker
        self.bert = bert_ranker

        self.ngram_weight = ngram_weight
        self.fasttext_weight = fasttext_weight
        self.bert_weight = bert_weight

    def _normalize(self, scores: list[float]) -> list[float]:
        """Min-Max нормализация оценок к диапазону [0, 1]"""
        if not scores:
            return []
        min_val = min(scores)
        max_val = max(scores)
        if max_val == min_val:
            return [1.0 if max_val > 0 else 0.0 for _ in scores]
        return [(s - min_val) / (max_val - min_val) for s in scores]

    def rank(self, sentence, original_word, candidates):
        if not candidates:
            return []

        # 1. Собираем сырые оценки для каждого кандидата
        raw_ngram = []
        raw_fasttext = []
        raw_bert = []

        for candidate in candidates:
            raw_ngram.append(self.ngram.score(sentence, original_word, candidate.word))
            raw_fasttext.append(self.fasttext.score(sentence, original_word, candidate.word))
            raw_bert.append(self.bert.score(sentence, original_word, candidate.word))

        # 2. Нормализуем массивы оценок
        norm_ngram = self._normalize(raw_ngram)
        norm_fasttext = self._normalize(raw_fasttext)
        norm_bert = self._normalize(raw_bert)

        # 3. Применяем веса к нормализованным оценкам
        ranked = []
        for i, candidate in enumerate(candidates):
            final_score = (
                    self.ngram_weight * norm_ngram[i] +
                    self.fasttext_weight * norm_fasttext[i] +
                    self.bert_weight * norm_bert[i]
            )

            ranked.append(
                RankedCandidate(
                    word=candidate.word,
                    source=candidate.source,
                    score=final_score
                )
            )

        # 4. Сортируем от лучшего к худшему
        ranked.sort(key=lambda x: x.score, reverse=True)
        return ranked