from dataclasses import dataclass


@dataclass
class AppliedCorrection:

    original: str

    corrected: str

    start: int

    end: int

    error_type: str

    confidence: float