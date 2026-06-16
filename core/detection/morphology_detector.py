from typing import List

from core.preprocessing import TokenInfo

from .models import DetectedError


class MorphologyDetector:

    def detect(
        self,
        tokens: List[TokenInfo]
    ) -> List[DetectedError]:

        errors = []

        for idx in range(len(tokens) - 1):

            first = tokens[idx]

            second = tokens[idx + 1]

            if (
                first.pos == "ADJF"
                and second.pos == "NOUN"
            ):

                first_case = {
                    g
                    for g in first.grammemes
                    if g in {
                        "nomn",
                        "gent",
                        "datv",
                        "accs",
                        "ablt",
                        "loct"
                    }
                }

                second_case = {
                    g
                    for g in second.grammemes
                    if g in {
                        "nomn",
                        "gent",
                        "datv",
                        "accs",
                        "ablt",
                        "loct"
                    }
                }

                if (
                    first_case
                    and second_case
                    and first_case != second_case
                ):

                    errors.append(
                        DetectedError(
                            token=f"{first.text} {second.text}",
                            position=idx,
                            start=first.start,
                            end=second.end,
                            error_type="grammar",
                            confidence=0.75,
                            description="Нарушено согласование"
                        )
                    )

        return errors