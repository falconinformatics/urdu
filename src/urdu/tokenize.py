"""Simple rule-based Urdu tokenizers."""

import re
from typing import List

# Urdu full stop (U+06D4), Arabic question mark (U+061F), plus ! ? .
_SENTENCE_END = re.compile(r"(?<=[\u06D4\u061F!?.])\s+")

# Words (letters, digits, combining marks, ZWNJ) or single punctuation symbols.
# Urdu punctuation (۔ ، ؛ ؟) is excluded from words so it becomes its own token.
_TOKEN = re.compile(r"[\w\u0610-\u061A\u064B-\u065F\u0670\u06D6-\u06ED\u200C]+|[^\w\s]", re.UNICODE)


def sentence_tokenize(text: str) -> List[str]:
    """Split Urdu text into sentences on Urdu and Latin sentence terminators."""
    return [s.strip() for s in _SENTENCE_END.split(text.strip()) if s.strip()]


def word_tokenize(text: str) -> List[str]:
    """Split Urdu text into word and punctuation tokens."""
    return _TOKEN.findall(text)
