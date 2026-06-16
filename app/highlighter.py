from PyQt6.QtGui import QTextCursor, QTextCharFormat, QColor


class ErrorHighlighter:
    COLORS = {"spelling": QColor("red"), "context": QColor("orange"), "grammar": QColor("blue")}

    def highlight(self, editor, corrections):
        selections = []
        for corr in corrections:
            cursor = editor.textCursor()
            cursor.setPosition(corr.start)
            cursor.setPosition(corr.end, QTextCursor.MoveMode.KeepAnchor)

            fmt = QTextCharFormat()
            fmt.setUnderlineStyle(QTextCharFormat.UnderlineStyle.SpellCheckUnderline)
            fmt.setUnderlineColor(self.COLORS.get(corr.error_type, QColor("red")))

            selection = editor.ExtraSelection()
            selection.cursor = cursor
            selection.format = fmt
            selections.append(selection)
        editor.setExtraSelections(selections)