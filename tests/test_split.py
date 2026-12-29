from urdukit.split import sentences


def test_sentences():
    assert sentences("وہ آیا۔ کیا آپ گئے؟ ہاں!") == ["وہ آیا۔", "کیا آپ گئے؟", "ہاں!"]
    assert sentences("Price is 3.5 lakh. Theek hai\nChalo") == ["Price is 3.5 lakh.", "Theek hai", "Chalo"]
    assert sentences("  ") == []


from urdukit.split import words  # noqa: E402


def test_words():
    assert words("اُس نے ۲٬۵۰۰ روپے دیے۔") == ["اس", "نے", "2,500", "روپے", "دیے"]
    assert words("Mera phone, kho gaya!") == ["Mera", "phone", "kho", "gaya"]
