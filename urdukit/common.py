"""Common words: Urdu = the usual Roman spelling."""

LIST = """میں=mein ہے=hai ہیں=hain اور=aur کا=ka کی=ki کے=ke کو=ko نے=ne سے=se پر=par یہ=yeh وہ=woh کیا=kya نہیں=nahi ہاں=haan جی=ji
آپ=aap تم=tum ہم=hum میرا=mera میری=meri میرے=mere آج=aaj کل=kal اب=ab یہاں=yahan وہاں=wahan کہاں=kahan کیسے=kaise کیوں=kyun کون=kaun
کب=kab بہت=bohat اچھا=acha اچھی=achi شکریہ=shukriya سلام=salam خدا=khuda حافظ=hafiz پاکستان=pakistan لاہور=lahore کراچی=karachi
اسلام=islam آباد=abad پشاور=peshawar کوئٹہ=quetta ملتان=multan گلگت=gilgit کتاب=kitab گھر=ghar پانی=pani کھانا=khana چائے=chai
دوست=dost بھائی=bhai بہن=behan ماں=maa باپ=baap بچے=bachay کام=kaam وقت=waqt دن=din رات=raat صبح=subah شام=shaam سال=saal
راستہ=rasta گاڑی=gari سڑک=sarak شہر=shehr ملک=mulk پہاڑ=pahar دریا=darya موسم=mausam بارش=barish گرمی=garmi سردی=sardi
بڑا=bara چھوٹا=chota نیا=naya پرانا=purana خوبصورت=khoobsurat ہو=ho تھا=tha تھی=thi جا=ja رہا=raha رہی=rahi رہے=rahe گیا=gaya
دو=do ایک=aik تین=teen چار=chaar پانچ=paanch پیسے=paise روپے=rupay بازار=bazaar دکان=dukaan سکول=school ہسپتال=hospital"""

TO_ROMAN = dict(pair.split("=") for pair in LIST.split())
