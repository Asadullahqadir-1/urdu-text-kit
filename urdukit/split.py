"""Cutting text into sentences and words."""
import re

END = re.compile(r"(?<=[۔؟!?])[\"”’)]*\s+|(?<=[^\d\s]\.)\s+(?=[^a-z])|\n+")


def sentences(text):
    return [s.strip() for s in END.split(text) if s and s.strip()]
