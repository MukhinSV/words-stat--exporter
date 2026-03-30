from typing import Protocol

from src.domain.models import DocumentStatistics


class StatisticsExporter(Protocol):
    def export(self, statistics: DocumentStatistics, output_path: str) -> None: ...
