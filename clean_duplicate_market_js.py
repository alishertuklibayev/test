from pathlib import Path

path = Path("static/js/main.js")
text = path.read_text(encoding="utf-8")
marker = "/* ---------- Ob-havo va valyuta kurslari ---------- */"
first = text.find(marker)
second = text.find(marker, first + len(marker))
if first < 0 or second < 0:
    raise SystemExit("Old va yangi market JS bloklari topilmadi; o'zgarish kiritilmadi.")
text = text[:first] + text[second:]
path.write_text(text, encoding="utf-8")
print("Eski takroriy market JS bloki olib tashlandi.")
