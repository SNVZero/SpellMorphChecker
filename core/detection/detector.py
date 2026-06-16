from .dictionary_manager import DictionaryManager
from .spell_detector import SpellDetector
from .context_detector import ContextDetector
from .symspell_detector import SymSpellDetector
from .morphology_detector import MorphologyDetector


class Detector:
    def __init__(self, dictionary_path: str, confusables_path: str):
        # Сначала создаем менеджер словаря
        self.dict_manager = DictionaryManager(dictionary_path)

        # Теперь корректно прокидываем зависимости
        self.spell_detector = SpellDetector(self.dict_manager)

        self.context_detector = ContextDetector(confusables_path)

        self.symspell_detector = SymSpellDetector(dictionary_path)

        self.morphology_detector = MorphologyDetector()

    def detect(self, tokens):
        errors = []

        errors.extend(self.spell_detector.detect(tokens))
        errors.extend(self.context_detector.detect(tokens))
        errors.extend(self.symspell_detector.detect(tokens))
        errors.extend(self.morphology_detector.detect(tokens))

        return errors