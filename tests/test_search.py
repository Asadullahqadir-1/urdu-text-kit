from urdukit.search import Notes


def notes():
    n = Notes()
    for t in ("میری کتاب گھر پر ہے", "gari ka tyre kharab hai", "لاہور میں آج بارش ہے", "kitab ki dukan bazaar mein hai"):
        n.add(t)
    return n


def test_one_question_finds_both_scripts():
    assert {t for _, t in notes().find("kitaab")} == {"میری کتاب گھر پر ہے", "kitab ki dukan bazaar mein hai"}
    assert notes().find("barish lahore")[0][1] == "لاہور میں آج بارش ہے"
    assert notes().find("گاڑی")[0][1] == "gari ka tyre kharab hai"
    assert notes().find("helicopter") == []
