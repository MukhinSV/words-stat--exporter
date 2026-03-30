import re
from collections import Counter
from typing import BinaryIO, Generator, Protocol

from src.domain.models import DocumentStatistics


class WordNormalizer(Protocol):
    def normalize(self, word: str) -> str: ...


class DocumentStatisticsCalculator:
    def __init__(self, normalizer: WordNormalizer):
        self._normalizer = normalizer

    @staticmethod
    def iter_lines(file: BinaryIO) -> Generator[str, None, None]:
        buffer = ""
        while chunk := file.read(1024 * 1024):
            text = buffer + chunk.decode("utf-8", errors="ignore")
            lines = text.split("\n")
            buffer = lines.pop()
            yield from lines
        if buffer:
            yield buffer

    def calculate(self, file: BinaryIO) -> DocumentStatistics:
        statistics = DocumentStatistics()
        for line_index, line in enumerate(self.iter_lines(file)):
            line_counter = Counter()
            for raw_word in line.split():
                normalized_word = self._normalizer.normalize(raw_word)
                if normalized_word:
                    line_counter[normalized_word] += 1
            for word, count in line_counter.items():
                statistics.register_line_word_count(word, line_index, count)
        return statistics


def cleanup_word(word: str) -> str:
    return re.sub(r"[^а-яa-z]", "", word.lower())
