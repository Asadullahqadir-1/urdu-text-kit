from urdukit import clean


def test_arabic_letters():
    assert clean.letters("كتاب") == "کتاب"
    assert clean.letters("پاكستاني") == "پاکستانی"
    assert clean.letters("آ") == clean.letters("ا\u0653") == "آ"
