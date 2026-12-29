"""Between Urdu letters and Roman letters. Urdu does not write short vowels, so this is a good guess, not a rule."""
import re

from .clean import latin_digits, letters, marks
from .common import TO_ROMAN
from .roman import key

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


SOUNDS = [("kh", "خ"), ("gh", "غ"), ("ch", "چ"), ("sh", "ش"), ("zh", "ژ"), ("ph", "پھ"), ("bh", "بھ"), ("th", "تھ"), ("dh", "دھ"),
          ("jh", "جھ"), ("aa", "ا"), ("ee", "ی"), ("oo", "و"), ("ai", "ی"), ("au", "و"), ("ou", "و"), ("b", "ب"), ("p", "پ"),
          ("t", "ت"), ("j", "ج"), ("h", "ہ"), ("d", "د"), ("r", "ر"), ("z", "ز"), ("s", "س"), ("f", "ف"), ("q", "ق"), ("k", "ک"),
          ("c", "ک"), ("g", "گ"), ("l", "ل"), ("m", "م"), ("n", "ن"), ("v", "و"), ("w", "و"), ("y", "ی"), ("x", "کس"), ("o", "و"),
          ("i", "ی"), ("u", "و"), ("e", "ے"), ("a", "ا")]
BY_ROMAN = {}
for _u, _r in TO_ROMAN.items():
    BY_ROMAN.setdefault(_r, _u)
BY_KEY = {}
for _r, _u in BY_ROMAN.items():
    BY_KEY.setdefault(key(_r), []).append(_u) if len(_r) > 3 else None


def guess(word):
    """Letter by letter. Short a, i and u inside a word are not written in Urdu."""
    out, i = "", 0
    while i < len(word):
        sound, letter = next(((s, u) for s, u in SOUNDS if word.startswith(s, i)), (word[i], word[i]))
        inside = 0 < i < len(word) - 1
        if i == 0 and sound == "aa":
            letter = "آ"
        elif i == 0 and sound[0] in "aeiou":
            letter = "ا" if len(sound) == 1 else "ا" + letter
        elif inside and sound in "aiue" and len(sound) == 1:
            letter = ""
        out, i = out + letter, i + len(sound)
    return out


def to_urdu(text):
    def one(m):
        w = m.group().lower()
        if w in BY_ROMAN:
            return BY_ROMAN[w]
        same = BY_KEY.get(key(w), []) if len(w) > 3 else []
        return same[0] if len(same) == 1 else guess(w)

    return re.sub("[A-Za-z]+", one, text).translate(str.maketrans({"?": "؟", ",": "،", ".": "۔", ";": "؛"}))
