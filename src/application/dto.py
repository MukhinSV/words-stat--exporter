from dataclasses import dataclass
from typing import BinaryIO


@dataclass(slots=True, frozen=True)
class ExportWordsStatisticsCommand:
    file: BinaryIO
    output_path: str
