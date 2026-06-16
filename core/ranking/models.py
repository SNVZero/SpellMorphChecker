from dataclasses import dataclass


@dataclass
class RankedCandidate:

    word: str

    source: str

    score: float