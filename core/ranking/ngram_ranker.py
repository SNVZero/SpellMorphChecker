from collections import defaultdict

from .base_ranker import BaseRanker


class NGramRanker(BaseRanker):

    def __init__(self):

        self.unigrams = defaultdict(int)

        self.bigrams = defaultdict(int)

        self.total_words = 0
    def fit(
        self,
        corpus: list[str]
    ):

        for sentence in corpus:

            words = sentence.lower().split()

            for word in words:

                self.unigrams[word] += 1

                self.total_words += 1

            for i in range(len(words) - 1):

                self.bigrams[
                    (words[i], words[i + 1])
                ] += 1
    def score(
        self,
        sentence: str,
        original_word: str,
        candidate: str
    ) -> float:

        words = sentence.split()

        try:

            idx = words.index(
                original_word
            )

        except ValueError:

            return 0.0

        words[idx] = candidate

        score = 0.0

        for i in range(len(words) - 1):

            left = words[i].lower()

            right = words[i + 1].lower()

            bigram = (
                self.bigrams[(left, right)] + 1
            )

            unigram = (
                self.unigrams[left]
                + len(self.unigrams)
            )

            score += bigram / unigram

        return score