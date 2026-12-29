"""A search that finds Urdu and Roman Urdu, in any spelling."""
import math
from collections import Counter

from .roman import key
from .script import script
from .small import without_small
from .translit import to_roman


def terms(text):
    """Both scripts become the same kind of key, so کتاب and kitaab meet."""
    out = []
    for w in without_small(text):
        out.append(w if w[0].isdigit() else key(to_roman(w) if script(w) == "urdu" else w) or w)
    return out


class Notes:
    def __init__(self):
        self.texts, self.counts = [], []

    def add(self, text):
        self.texts.append(text)
        self.counts.append(Counter(terms(text)))

    def find(self, question, many=3):
        """[(score, text)], best first. Rare words count more."""
        asked, n = set(terms(question)), len(self.texts)
        have = {t: sum(t in c for c in self.counts) for t in asked}
        scored = []
        for text, c in zip(self.texts, self.counts):
            score = sum(math.log(1 + n / have[t]) * c[t] / (c[t] + 1) for t in asked if t in c)
            if score:
                scored.append((round(score, 3), text))
        return sorted(scored, key=lambda s: -s[0])[:many]
