"""Very common words, to leave out when you look for the subject of a text."""
from .split import words

URDU = set("""کا کی کے کو نے سے میں پر تک اور یا کہ جو یہ وہ اس ان ہے ہیں تھا تھی تھے ہو ہوا ہوئی ہوئے گا گی گے بھی ہی تو نہیں نہ کر
کیا کیوں کب ایک اپنے اپنی اپنا ہم آپ تم میرا میری میرے ہمارا آپ کچھ بہت لیے ساتھ بعد رہا رہی رہے گیا گئی گئے جب اگر لیکن مگر""".split())
ROMAN = set("""ka ki ke ko ne se mein main me par pe tak aur ya k jo ye yeh wo woh is us in un hai hain he tha thi the ho hua hui
ga gi ge bhi hi to nahi nahin nhi na kar kya kia kyun kab ek apne apni apna hum ham aap ap tum mera meri mere kuch bohat bahut
liye sath baad raha rahi rahe gaya gayi gaye jab agar lekin magar""".split())


def without_small(text):
    return [w for w in words(text) if w not in URDU and w.lower() not in ROMAN]
