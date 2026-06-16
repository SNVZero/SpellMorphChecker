from abc import ABC
from abc import abstractmethod


class BaseRanker(ABC):

    @abstractmethod
    def score(
        self,
        sentence: str,
        original_word: str,
        candidate: str
    ) -> float:
        pass