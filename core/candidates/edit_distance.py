from rapidfuzz.distance import Levenshtein


class EditDistanceGenerator:

    def __init__(
        self,
        dictionary: set[str],
        max_distance: int = 2
    ):

        self.dictionary = dictionary
        self.max_distance = max_distance

    def generate(
        self,
        word: str
    ) -> list[str]:

        candidates = []

        for candidate in self.dictionary:

            distance = Levenshtein.distance(
                word,
                candidate
            )

            if distance <= self.max_distance:

                candidates.append(candidate)

        return candidates