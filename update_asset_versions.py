from pathlib import Path

p = Path("templates/base.html")
s = p.read_text(encoding="utf-8")
old_js = '<script src="{% static \'js/main.js\' %}"></script>'
new_js = '<script src="{% static \'js/main.js\' %}?v=20261209-currency2"></script>'
if s.count(old_js) != 1:
    raise SystemExit("main.js script tag topilmadi yoki takrorlangan.")
s = s.replace(old_js, new_js, 1)
p.write_text(s, encoding="utf-8")
print("JavaScript cache versiyasi yangilandi.")
