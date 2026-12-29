from urdukit import clean


def test_arabic_letters():
    assert clean.letters("كتاب") == "کتاب"
    assert clean.letters("پاكستاني") == "پاکستانی"
    assert clean.letters("آ") == clean.letters("ا\u0653") == "آ"


def test_marks():
    assert clean.marks("اُردُو") == "اردو"
    assert clean.marks("آم") == "آم"
    assert clean.marks("مدرّس") == "مدرس"


def test_spaces():
    assert clean.spaces("\ufeffسلام  \u200fدنیا ") == "سلام دنیا"
    assert clean.spaces("سـلام") == "سلام"
    assert clean.spaces("a \t b\nc") == "a b\nc"


def test_digits():
    assert clean.latin_digits("۱۴ اگست ١٩٤٧") == "14 اگست 1947"
    assert clean.urdu_digits("سال 2026") == "سال ۲۰۲۶"
    assert float(clean.latin_digits("۳٫۵")) == 3.5


def test_clean_makes_different_typing_equal():
    ways = ["میری كتاب ۵", "مِیری  کتاب 5", "\u200fميري کتـاب ٥"]
    assert {clean.clean(w) for w in ways} == {"میری کتاب 5"}
