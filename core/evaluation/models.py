from dataclasses import dataclass


@dataclass
class EvaluationSample:

    original_text: str

    corrected_text: str


@dataclass
class EvaluationResult:

    total_samples: int

    detection_precision: float

    detection_recall: float

    detection_f1: float

    correction_accuracy: float