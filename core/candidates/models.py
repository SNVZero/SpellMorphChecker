from dataclasses import dataclass


@dataclass
class Candidate:

    word: str

    source: str

    score: float = 0.0