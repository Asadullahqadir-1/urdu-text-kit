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
