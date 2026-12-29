"""Numbers in words, with hazaar, lakh and crore."""
from .clean import letters

WORDS = """صفر ایک دو تین چار پانچ چھ سات آٹھ نو دس گیارہ بارہ تیرہ چودہ پندرہ سولہ سترہ اٹھارہ انیس بیس اکیس بائیس تئیس چوبیس پچیس چھبیس
ستائیس اٹھائیس انتیس تیس اکتیس بتیس تینتیس چونتیس پینتیس چھتیس سینتیس اڑتیس انتالیس چالیس اکتالیس بیالیس تینتالیس چوالیس پینتالیس چھیالیس
سینتالیس اڑتالیس انچاس پچاس اکاون باون ترپن چون پچپن چھپن ستاون اٹھاون انسٹھ ساٹھ اکسٹھ باسٹھ تریسٹھ چونسٹھ پینسٹھ چھیاسٹھ سڑسٹھ اڑسٹھ
انہتر ستر اکہتر بہتر تہتر چوہتر پچہتر چھہتر ستتر اٹھہتر اناسی اسی اکیاسی بیاسی تراسی چوراسی پچاسی چھیاسی ستاسی اٹھاسی نواسی نوے
اکانوے بانوے ترانوے چورانوے پچانوے چھیانوے ستانوے اٹھانوے ننانوے""".split()
STEPS = [(10 ** 11, "کھرب"), (10 ** 9, "ارب"), (10 ** 7, "کروڑ"), (10 ** 5, "لاکھ"), (1000, "ہزار"), (100, "سو")]


def say(n):
    """2550000 -> پچیس لاکھ پچاس ہزار"""
    if n < 0:
        return "منفی " + say(-n)
    if n < 100:
        return WORDS[n]
    size, name = next(s for s in STEPS if n >= s[0])
    rest = n % size
    return f"{say(n // size)} {name}" + (f" {say(rest)}" if rest else "")


VALUE = {w: i for i, w in enumerate(WORDS)}
SIZE = {name: size for size, name in STEPS}


def read(text):
    """پچیس لاکھ پچاس ہزار -> 2550000"""
    words = [w for w in letters(text).split() if w != "اور"]
    below = words[:1] == ["منفی"]
    done, now = 0, None
    for w in words[1:] if below else words:
        if w in VALUE:
            if now is not None and now % 100:
                raise ValueError(f"I cannot read this number: {text}")
            now = (now or 0) + VALUE[w]
        elif w == "سو":
            now = (1 if now is None else now) * 100
        elif w in SIZE:
            done, now = done + (1 if now is None else now) * SIZE[w], None
        else:
            raise ValueError(f"{w} is not a number")
    if not words:
        raise ValueError("there is no number")
    return (done + (now or 0)) * (-1 if below else 1)
