"""Cutting text into sentences and words."""
import re

from .clean import clean

END = re.compile(r"(?<=[۔؟!?])[\"”’)]*\s+|(?<=[^\d\s]\.)\s+(?=[^a-z])|\n+")


def sentences(text):
    return [s.strip() for s in END.split(text) if s and s.strip()]


WORD = re.compile(r"\d+(?:[.,]\d+)*|[^\W\d_]+(?:['’][^\W\d_]+)*")


def words(text):
    """Words and numbers, without punctuation."""
    return WORD.findall(clean(text))
