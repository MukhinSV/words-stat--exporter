from src.application.use_cases import ExportWordsStatisticsUseCase
from src.domain.services import DocumentStatisticsCalculator
from src.infrastructure.exporters import ExcelStatisticsExporter
from src.infrastructure.files import LocalFileStorage
from src.infrastructure.normalizers import PymorphyWordNormalizer


def build_export_words_statistics_use_case() -> ExportWordsStatisticsUseCase:
    calculator = DocumentStatisticsCalculator(normalizer=PymorphyWordNormalizer())
    exporter = ExcelStatisticsExporter()
    return ExportWordsStatisticsUseCase(calculator=calculator, exporter=exporter)


def build_local_file_storage() -> LocalFileStorage:
    return LocalFileStorage()
