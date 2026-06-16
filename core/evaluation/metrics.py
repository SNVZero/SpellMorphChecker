class DetectionMetrics:
    @staticmethod
    def precision(tp: int, fp: int) -> float:
        if tp + fp == 0:
            return 0.0
        return tp / (tp + fp)

    @staticmethod
    def recall(tp: int, fn: int) -> float:
        if tp + fn == 0:
            return 0.0
        return tp / (tp + fn)

    @staticmethod
    def f1(precision: float, recall: float) -> float:
        if precision + recall == 0:
            return 0.0
        return 2 * precision * recall / (precision + recall)


class CorrectionMetrics:
    @staticmethod
    def accuracy(correct_corrections: int, total_errors: int) -> float:
        if total_errors == 0:
            return 0.0
        return correct_corrections / total_errors