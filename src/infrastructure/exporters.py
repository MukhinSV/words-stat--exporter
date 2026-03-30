from pathlib import Path

from openpyxl import Workbook

from src.application.ports import StatisticsExporter
from src.domain.models import DocumentStatistics


class ExcelStatisticsExporter(StatisticsExporter):
    def export(self, statistics: DocumentStatistics, output_path: str) -> None:
        Path(output_path).parent.mkdir(parents=True, exist_ok=True)
        workbook = Workbook(write_only=True)
        worksheet = workbook.create_sheet()
        worksheet.append(["Словоформа", "Кол-во в документе", "Кол-во по строкам"])
        for word_stat in statistics.iter_word_stats():
            worksheet.append(
                [
                    word_stat.word,
                    word_stat.total_count,
                    ",".join(str(count) for count in word_stat.line_counts),
                ]
            )
        workbook.save(output_path)
