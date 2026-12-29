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


HIDDEN = re.compile("[\u200b\u200d-\u200f\u202a-\u202e\u2060-\u2069\ufeff\u0640]")


def spaces(text):
    """Drops what nobody can see, and makes every gap one space. The half space \u200c becomes a space."""
    return re.sub(r"[^\S\n]+", " ", HIDDEN.sub("", text).replace("\u200c", " ")).strip()


TO_LATIN = str.maketrans("۰۱۲۳۴۵۶۷۸۹٠١٢٣٤٥٦٧٨٩٫٬", "01234567890123456789.,")
TO_URDU = str.maketrans("0123456789٠١٢٣٤٥٦٧٨٩", "۰۱۲۳۴۵۶۷۸۹" * 2)


def latin_digits(text):
    return text.translate(TO_LATIN)


def urdu_digits(text):
    return text.translate(TO_URDU)


def clean(text):
    """For comparing and searching: one way to write each word."""
    return latin_digits(spaces(marks(letters(text))))
