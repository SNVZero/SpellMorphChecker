from PyQt6.QtWidgets import (
    QWidget,
    QPushButton,
    QTextEdit,
    QFileDialog,
    QVBoxLayout
)

from evaluation import (
    DatasetLoader,
    Benchmark,
    ReportGenerator
)


class EvaluationWidget(QWidget):

    def __init__(
        self,
        corrector
    ):
        super().__init__()

        self.corrector = corrector

        layout = QVBoxLayout()

        self.load_btn = QPushButton(
            "Запустить оценку"
        )

        self.report_box = QTextEdit()

        self.report_box.setReadOnly(
            True
        )

        layout.addWidget(
            self.load_btn
        )

        layout.addWidget(
            self.report_box
        )

        self.setLayout(layout)

        self.load_btn.clicked.connect(
            self.run_evaluation
        )

    def run_evaluation(self):

        path, _ = (
            QFileDialog.getOpenFileName(
                self,
                "Выберите датасет",
                "",
                "*.json"
            )
        )

        if not path:
            return

        loader = DatasetLoader()

        dataset = loader.load(path)

        benchmark = Benchmark(
            self.corrector
        )

        result = benchmark.evaluate(
            dataset
        )

        report = (
            ReportGenerator.generate(
                result
            )
        )

        self.report_box.setText(
            report
        )