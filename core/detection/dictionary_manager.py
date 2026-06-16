from pathlib import Path


class DictionaryManager:
    def __init__(self, dictionary_path: str):
        self.dictionary_path = Path(dictionary_path)
        self.words = set()
        self.load()

    def load(self):
        with open(self.dictionary_path, "r", encoding="utf-8") as f:
            for line in f:
                # Разбиваем строку по пробелам (на случай формата "слово частота")
                parts = line.strip().split()
                if parts:
                    word = parts[0].lower() # Берем только первое значение — само слово
                    self.words.add(word)

    def contains(self, word: str) -> bool:
        return word.lower() in self.words

    def size(self):
        return len(self.words)