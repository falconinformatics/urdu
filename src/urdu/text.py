"""Basic Urdu text processing and normalization utilities."""

import re
import unicodedata

# Unicode blocks used by Urdu (Arabic, Arabic Supplement, presentation forms).
_URDU_RANGES = (
    (0x0600, 0x06FF),
    (0x0750, 0x077F),
    (0xFB50, 0xFDFF),
    (0xFE70, 0xFEFF),
)

# Arabic code points commonly typed in place of their Urdu equivalents.
_CHAR_MAP = {
    "\u064A": "\u06CC",  # Arabic yeh -> Farsi/Urdu yeh
    "\u0649": "\u06CC",  # Alef maksura -> Urdu yeh
    "\u0643": "\u06A9",  # Arabic kaf -> keheh
    "\u06C0": "\u06C2",  # Heh with yeh above -> heh goal with hamza above
}

# Harakat (short vowels, tanween, shadda, sukun) and superscript alef.
_DIACRITICS = re.compile("[\u064B-\u065F\u0670]")

_WESTERN = "0123456789"
_URDU_DIGITS = "\u06F0\u06F1\u06F2\u06F3\u06F4\u06F5\u06F6\u06F7\u06F8\u06F9"
_ARABIC_INDIC = "\u0660\u0661\u0662\u0663\u0664\u0665\u0666\u0667\u0668\u0669"

_TO_URDU_DIGITS = str.maketrans(_WESTERN + _ARABIC_INDIC, _URDU_DIGITS * 2)
_TO_WESTERN_DIGITS = str.maketrans(_URDU_DIGITS + _ARABIC_INDIC, _WESTERN * 2)


def is_urdu_char(ch: str) -> bool:
    """Return True if a single character belongs to the Urdu/Arabic script blocks."""
    if len(ch) != 1:
        raise ValueError("is_urdu_char expects a single character")
    cp = ord(ch)
    return any(lo <= cp <= hi for lo, hi in _URDU_RANGES)


def contains_urdu(text: str) -> bool:
    """Return True if the text contains at least one Urdu-script character."""
    return any(is_urdu_char(c) for c in text)


def urdu_ratio(text: str) -> float:
    """Fraction of letters in ``text`` that are Urdu script (0.0 to 1.0)."""
    letters = [c for c in text if c.isalpha()]
    if not letters:
        return 0.0
    return sum(is_urdu_char(c) for c in letters) / len(letters)


def remove_diacritics(text: str) -> str:
    """Strip Urdu/Arabic diacritics (zabar, zer, pesh, tanween, shadda, ...)."""
    return _DIACRITICS.sub("", text)


def normalize_whitespace(text: str) -> str:
    """Collapse runs of whitespace into single spaces and trim the ends."""
    return " ".join(text.split())


def normalize(text: str, diacritics: bool = True, digits: bool = False) -> str:
    """Normalize Urdu text.

    - Applies Unicode NFKC (folds presentation forms to base letters).
    - Maps Arabic look-alike letters to their standard Urdu code points.
    - Removes diacritics unless ``diacritics=False``.
    - Converts digits to Urdu digits when ``digits=True``.
    - Collapses whitespace.
    """
    text = unicodedata.normalize("NFKC", text)
    text = "".join(_CHAR_MAP.get(c, c) for c in text)
    if diacritics:
        text = remove_diacritics(text)
    if digits:
        text = to_urdu_digits(text)
    return normalize_whitespace(text)


def to_urdu_digits(text: str) -> str:
    """Convert Western (0-9) and Arabic-Indic digits to Urdu digits."""
    return text.translate(_TO_URDU_DIGITS)


def to_western_digits(text: str) -> str:
    """Convert Urdu and Arabic-Indic digits to Western digits (0-9)."""
    return text.translate(_TO_WESTERN_DIGITS)
