"""Between Urdu letters and Roman letters. Urdu does not write short vowels, so this is a good guess, not a rule."""
import re

from .clean import latin_digits, letters, marks
from .common import TO_ROMAN

ROMAN = {
    "ا": "a", "آ": "aa", "ب": "b", "پ": "p", "ت": "t", "ٹ": "t", "ث": "s", "ج": "j", "چ": "ch", "ح": "h", "خ": "kh", "د": "d",
    "ڈ": "d", "ذ": "z", "ر": "r", "ڑ": "r", "ز": "z", "ژ": "zh", "س": "s", "ش": "sh", "ص": "s", "ض": "z", "ط": "t", "ظ": "z",
    "ع": "a", "غ": "gh", "ف": "f", "ق": "q", "ک": "k", "گ": "g", "ل": "l", "م": "m", "ن": "n", "ں": "n", "و": "o", "ہ": "h",
    "ھ": "h", "ء": "", "ی": "i", "ے": "e", "ئ": "", "ؤ": "o", "ۃ": "t", "۔": ".", "،": ",", "؟": "?", "؛": ";",
}


def spell(word):
    """Letter by letter, with a short a where two consonants would stand together."""
    out, w = "", marks(letters(word))
    for i, c in enumerate(w):
        new = ROMAN.get(c, c)
        if c in "وی" and i == 0:
            new = "w" if c == "و" else "y"
        elif c in "وی" and i + 1 < len(w) and w[i + 1] in "اآےی":
            new = "w" if c == "و" else "y"
        if out and out[-1] not in "aeiouwy" and new and new[0] not in "aeiohwy.,?;" and new[0].isalpha() and out[-1].isalpha() \
                and i < len(w) - 1 and i == 1:
            new = "a" + new
        out += new
    return out


def to_roman(text):
    text = latin_digits(marks(letters(text)))
    text = re.sub("[\u0620-\u06d3\u06fa-\u06ff]+", lambda m: TO_ROMAN.get(m.group()) or spell(m.group()), text)
    return text.translate(str.maketrans("،؛؟۔", ",;?."))
