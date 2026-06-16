from typing import List
from .models import TokenInfo
from .text_cleaner import TextCleaner
from .tokenizer import Tokenizer
from .normalizer import Normalizer
from .morph_analyzer import MorphAnalyzerWrapper


class Preprocessor:
    def __init__(self, clean_text: bool = False):
        self.cleaner = TextCleaner()
        self.tokenizer = Tokenizer()
        self.normalizer = Normalizer()
        self.morph = MorphAnalyzerWrapper()

        # Флаг для контроля очистки. 
        # Если True - текст очищается, но индексы start/end могут сместиться!
        # Для UI-редактора (highlighter) лучше передавать False.
        self.clean_text = clean_text

    def process(self, text: str) -> List[TokenInfo]:
        """
        Главный метод предобработки. Прогоняет текст через все этапы пайплайна.
        """
        if not text:
            return []

        # 1. Очистка текста (опционально, чтобы не сломать индексы UI)
        working_text = self.cleaner.clean(text) if self.clean_text else text
        tokens_info = []

        # 2. Токенизация с получением позиций
        for token_text, start, end in self.tokenizer.tokenize_with_spans(working_text):

            # Определяем, состоит ли токен из букв (учитываем дефисы внутри слов!)
            is_alpha = any(c.isalpha() for c in token_text)
            # Если нет букв и нет цифр — считаем пунктуацией
            is_punctuation = not is_alpha and not any(c.isdigit() for c in token_text)

            # 3. Нормализация (нижний регистр, ё -> е)
            normalized_text = self.normalizer.normalize_word(token_text)

            # 4. Морфологический анализ
            if is_alpha:
                lemma = self.morph.lemma(normalized_text)
                pos = self.morph.pos(normalized_text)
                grammemes = self.morph.grammemes(normalized_text)
            else:
                lemma = normalized_text
                pos = "PUNCT" if is_punctuation else "NUM"
                grammemes = set()

            # 5. Сборка датакласса
            tokens_info.append(
                TokenInfo(
                    text=token_text,
                    lemma=lemma,
                    pos=pos,
                    grammemes=grammemes,
                    is_alpha=is_alpha,
                    is_punctuation=is_punctuation,
                    start=start,
                    end=end
                )
            )

        return tokens_info