import pymorphy3

from src.domain.services import WordNormalizer, cleanup_word


class PymorphyWordNormalizer(WordNormalizer):
    def __init__(self):
        self._morph = pymorphy3.MorphAnalyzer()

    def normalize(self, word: str) -> str:
        cleaned_word = cleanup_word(word)
        if not cleaned_word:
            return ""
        return self._morph.parse(cleaned_word)[0].normal_form
