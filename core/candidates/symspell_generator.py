from symspellpy import SymSpell, Verbosity

from symspellpy import SymSpell
import io  # Обязательно добавьте этот импорт


class SymSpellGenerator:
    def __init__(self, dictionary_path: str):
        self.symspell = SymSpell(max_dictionary_edit_distance=2)

        # Открываем файл с явным указанием encoding="utf-8"
        with io.open(dictionary_path, "r", encoding="utf-8") as f:
            self.symspell.load_dictionary(
                f,  # Передаем объект файла, а не строку пути
                term_index=0,
                count_index=1,
                separator=" "
            )

    def generate(self, word: str) -> list[str]:
        suggestions = self.symspell.lookup(word, verbosity=0)
        return [s.term for s in suggestions]

        return [s.term for s in suggestions]