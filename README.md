# urdu-text-kit

Tools for Urdu and Roman Urdu text in plain Python. No model, no internet, no other library.

```
python -m urdukit roman "آپ کہاں جا رہے ہیں؟"      # aap kahan ja rahe hain?
python -m urdukit urdu "aap kahan ja rahe hain?"   # آپ کہاں جا رہے ہیں؟
python -m urdukit number 2550000                   # پچیس لاکھ پچاس ہزار
python -m urdukit number "پچیس لاکھ"               # 2,500,000
python -m urdukit clean "ميري  كتاب"               # میری کتاب
```

## In your own code

| File | What it does |
|---|---|
| `clean.py` | Arabic letters to Urdu ones, marks, invisible signs, digits |
| `script.py` | Urdu, Roman or mixed? |
| `split.py`, `small.py` | Sentences, words, very common words |
| `roman.py` | nahi = nahin = nhi, and the word that was meant |
| `translit.py` | Urdu to Roman and back |
| `numbers.py`, `dates.py` | Numbers and dates in words, both ways |
| `keywords.py`, `search.py` | What a text is about, and a search where `kitaab` finds کتاب |

```python
from urdukit.search import Notes

notes = Notes()
notes.add("میری کتاب گھر پر ہے")
notes.find("kitaab")
```

## Where it is weak

Urdu does not write short vowels, so words that are not in the small list in `common.py` are guessed letter by letter:
گلگت would be `galgt` without the list. Adding words to that list is the easiest way to make it better.

## Test

```
pip install -r requirements.txt
pytest
```
