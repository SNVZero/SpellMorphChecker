class CorrectionMetrics:

    @staticmethod
    def accuracy(
        correct_corrections: int,
        total_errors: int
    ) -> float:

        if total_errors == 0:
            return 0.0

        return (
            correct_corrections
            / total_errors
        )