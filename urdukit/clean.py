"""The same word can be typed in many ways. These functions make them equal."""
import re
import unicodedata

# Arabic keyboards write some letters with other codes that look the same
LETTERS = str.maketrans({"ي": "ی", "ى": "ی", "ك": "ک", "ه": "ہ", "ة": "ۃ", "ٱ": "ا"})


def letters(text):
    return unicodedata.normalize("NFC", text).translate(LETTERS)


MARKS = re.compile("[\u0610-\u061a\u064b-\u0652\u0656-\u065f\u0670\u06d6-\u06ed]")


def marks(text):
    """اُردُو -> اردو. The madda of آ stays, because it is part of the letter."""
    return MARKS.sub("", unicodedata.normalize("NFC", text))
