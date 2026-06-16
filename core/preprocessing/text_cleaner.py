import re


class TextCleaner:

    MULTI_SPACE = re.compile(r"\s+")
    MULTI_NEWLINE = re.compile(r"\n+")

    def clean(self, text: str) -> str:
        if not text:
            return ""

        text = text.replace("\u00A0", " ")

        text = self.MULTI_NEWLINE.sub("\n", text)

        text = self.MULTI_SPACE.sub(" ", text)

        return text.strip()