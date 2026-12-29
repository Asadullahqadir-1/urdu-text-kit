from urdukit.split import sentences


def test_sentences():
    assert sentences("وہ آیا۔ کیا آپ گئے؟ ہاں!") == ["وہ آیا۔", "کیا آپ گئے؟", "ہاں!"]
    assert sentences("Price is 3.5 lakh. Theek hai\nChalo") == ["Price is 3.5 lakh.", "Theek hai", "Chalo"]
    assert sentences("  ") == []
