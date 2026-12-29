"""Dates the way they are written in Urdu."""
from datetime import date

from .clean import clean, urdu_digits

MONTHS = "جنوری فروری مارچ اپریل مئی جون جولائی اگست ستمبر اکتوبر نومبر دسمبر".split()
DAYS = "پیر منگل بدھ جمعرات جمعہ ہفتہ اتوار".split()


def write(day, weekday=False):
    """14 August 1947 -> ۱۴ اگست ۱۹۴۷"""
    text = urdu_digits(f"{day.day} {MONTHS[day.month - 1]} {day.year}")
    return f"{DAYS[day.weekday()]}، {text}" if weekday else text


def read(text):
    parts = clean(text).replace("،", " ").split()
    if parts and parts[0] in DAYS:
        parts = parts[1:]
    if len(parts) != 3 or parts[1] not in MONTHS:
        raise ValueError(f"I cannot read this date: {text}")
    return date(int(parts[2]), MONTHS.index(parts[1]) + 1, int(parts[0]))
