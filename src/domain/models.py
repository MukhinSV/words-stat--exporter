from dataclasses import dataclass, field


@dataclass(slots=True, frozen=True)
class WordStat:
    word: str
    total_count: int
    line_counts: tuple[int, ...]


@dataclass(slots=True)
class DocumentStatistics:
    _word_totals: dict[str, int] = field(default_factory=dict)
    _line_stats: dict[str, dict[int, int]] = field(default_factory=dict)
    _max_line_index: int = -1

    def register_line_word_count(self, word: str, line_index: int, count: int) -> None:
        self._max_line_index = max(self._max_line_index, line_index)
        self._word_totals[word] = self._word_totals.get(word, 0) + count
        line_map = self._line_stats.setdefault(word, {})
        line_map[line_index] = count

    @property
    def max_line_index(self) -> int:
        return self._max_line_index

    def iter_word_stats(self) -> tuple[WordStat, ...]:
        result: list[WordStat] = []
        line_count = self._max_line_index + 1
        for word, total_count in self._word_totals.items():
            line_map = self._line_stats.get(word, {})
            result.append(
                WordStat(
                    word=word,
                    total_count=total_count,
                    line_counts=tuple(line_map.get(i, 0) for i in range(line_count)),
                )
            )
        return tuple(result)
