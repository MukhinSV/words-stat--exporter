from dataclasses import dataclass
from datetime import datetime
from pathlib import Path
from typing import BinaryIO


@dataclass(slots=True, frozen=True)
class StoredFilePaths:
    input_path: str
    output_path: str


class LocalFileStorage:
    def __init__(
        self,
        upload_dir: str = "uploaded_files",
        export_dir: str = "exported_stats_to_excel",
    ):
        self._upload_dir = Path(upload_dir)
        self._export_dir = Path(export_dir)

    def build_paths(self, original_filename: str) -> StoredFilePaths:
        timestamp = datetime.now().replace(microsecond=0)
        stem = Path(original_filename).stem
        input_path = self._upload_dir / f"{stem}_{timestamp.date()}_{timestamp.time()}.txt"
        output_path = self._export_dir / f"{stem}_stat_{timestamp.date()}_{timestamp.time()}.xlsx"
        return StoredFilePaths(str(input_path), str(output_path))

    def save_upload(self, path: str, content: bytes) -> None:
        file_path = Path(path)
        file_path.parent.mkdir(parents=True, exist_ok=True)
        file_path.write_bytes(content)

    def open_binary(self, path: str) -> BinaryIO:
        return Path(path).open("rb")
