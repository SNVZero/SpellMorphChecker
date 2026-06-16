from PyQt6.QtCore import pyqtSignal, QTimer, Qt
from PyQt6.QtGui import QTextCursor
from PyQt6.QtWidgets import QTextEdit, QMenu

class TextEditor(QTextEdit):
    text_changed_delayed = pyqtSignal(str)

    def __init__(self):
        super().__init__()
        self.timer = QTimer()
        self.timer.setSingleShot(True)
        self.timer.timeout.connect(lambda: self.text_changed_delayed.emit(self.toPlainText()))
        self.textChanged.connect(lambda: self.timer.start(500))
        self.setContextMenuPolicy(Qt.ContextMenuPolicy.CustomContextMenu)
        self.customContextMenuRequested.connect(self.show_spell_menu)
        self.get_candidates_callback = None

    def show_spell_menu(self, pos):
        if not self.get_candidates_callback: return
        cursor = self.cursorForPosition(pos)
        cursor.select(QTextCursor.SelectionType.WordUnderCursor)
        word = cursor.selectedText()
        if not word: return

        candidates = self.get_candidates_callback(word)
        menu = QMenu(self)
        for cand in candidates:
            # cand здесь - это кортеж (CandidateObj, score)
            cand_obj = cand[0] if isinstance(cand, tuple) else cand
            action = menu.addAction(cand_obj.word)
            action.triggered.connect(lambda _, w=cand_obj.word: self.replace_word(cursor, w))
        menu.exec(self.mapToGlobal(pos))

    def replace_word(self, cursor, new_word):
        cursor.insertText(new_word)

    def _emit_delayed(self):
        text = self.toPlainText()
        print(f"DEBUG: Автопроверка запущена для текста: {text[:20]}...")  # Проверка, доходит ли сигнал
        self.text_changed_delayed.emit(text)