from .models import EvaluationResult


class ReportGenerator:

    @staticmethod
    def generate(
        result: EvaluationResult
    ) -> str:

        lines = [

            "===== EVALUATION REPORT =====",

            f"Samples: {result.total_samples}",

            "",

            "Detection:",

            f"Precision: {result.detection_precision:.4f}",
            f"Recall:    {result.detection_recall:.4f}",
            f"F1-score:  {result.detection_f1:.4f}",

            "",

            "Correction:",

            f"Accuracy:  {result.correction_accuracy:.4f}"
        ]

        return "\n".join(lines)