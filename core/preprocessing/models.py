from dataclasses import dataclass


@dataclass
class TokenInfo:

    text: str

    lemma: str

    pos: str

    grammemes: set[str]

    is_alpha: bool

    is_punctuation: bool

    start: int

    end: int