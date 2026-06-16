from dataclasses import dataclass


@dataclass
class DetectedError:

    token: str

    position: int

    start: int

    end: int

    error_type: str

    confidence: float

    description: str = ""