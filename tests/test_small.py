from urdukit.small import without_small


def test_without_small():
    assert without_small("لاہور میں بہت بارش ہوئی ہے") == ["لاہور", "بارش"]
    assert without_small("Lahore mein bohat barish hui hai") == ["Lahore", "barish"]
