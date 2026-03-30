from src.application.dto import ExportWordsStatisticsCommand
from src.application.ports import StatisticsExporter
from src.domain.services import DocumentStatisticsCalculator


class ExportWordsStatisticsUseCase:
    def __init__(
        self,
        calculator: DocumentStatisticsCalculator,
        exporter: StatisticsExporter,
    ):
        self._calculator = calculator
        self._exporter = exporter

    def execute(self, command: ExportWordsStatisticsCommand) -> str:
        statistics = self._calculator.calculate(command.file)
        self._exporter.export(statistics, command.output_path)
        return command.output_path
