import re
from typing import List


class Tokenizer:

    TOKEN_PATTERN = re.compile(
        r"[A-Za-zА-Яа-яЁё0-9\-]+|[^\w\s]",
        re.UNICODE
    )

    def tokenize(self, text: str) -> List[str]:
        return self.TOKEN_PATTERN.findall(text)

    def tokenize_with_spans(self, text: str):

        for match in self.TOKEN_PATTERN.finditer(text):
            yield (
                match.group(),
                match.start(),
                match.end()
            )