"""URDU - Urdu Language Resources & Digital Utilities.

A Python framework for Urdu language processing, computational linguistics
and digital text intelligence. Developed and maintained by Falcon Informatics.

This is an early release. It ships a small set of text utilities; the wider
framework described in the README is under active development.
"""

from .text import (
    is_urdu_char,
    contains_urdu,
    urdu_ratio,
    normalize,
    remove_diacritics,
    normalize_whitespace,
    to_urdu_digits,
    to_western_digits,
)
from .tokenize import word_tokenize, sentence_tokenize

__version__ = "0.0.1"
__author__ = "Falcon Informatics"

__all__ = [
    "is_urdu_char",
    "contains_urdu",
    "urdu_ratio",
    "normalize",
    "remove_diacritics",
    "normalize_whitespace",
    "to_urdu_digits",
    "to_western_digits",
    "word_tokenize",
    "sentence_tokenize",
    "__version__",
]
