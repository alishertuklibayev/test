# 1news.uz — Django yangiliklar sayti

Loyiha Python, Django, SQLite, HTML, CSS va JavaScript asosida ishlaydi.

## Ishga tushirish (Windows / PyCharm terminal)

Loyiha papkasida quyidagi buyruqlarni bajaring:

```powershell
.\venv\Scripts\Activate.ps1
py manage.py migrate
py manage.py seed_categories
py manage.py runserver
```

Sayt: http://127.0.0.1:8000/  
Admin panel: http://127.0.0.1:8000/admin/

Birinchi marta administrator yaratish:

```powershell
py manage.py createsuperuser
```

## Kun.uz manbali yangilik qo'shish

1. Admin panelda **Yangiliklar** → **Add** bo'limiga kiring.
2. Sarlavha, qisqa mazmun va to'liq matnni o'zbek tilida, o'z so'zlaringiz bilan kiriting.
3. Kategoriya, rasm va teglarni tanlang.
4. **Manba nomi** maydoniga `Kun.uz` yozing.
5. **Asl maqola havolasi** maydoniga Kun.uz maqolasining to'liq URL manzilini kiriting.
6. **Chop etilgan** belgilanganini tekshirib, saqlang.

Manba nomi va havolasi maqola sahifasida ko'rinadi. Bosh sahifa, kategoriya, qidiruv va tezkor yangiliklar lentasi bazadagi chop etilgan maqolalarni avtomatik ko'rsatadi.

Mualliflik huquqini hurmat qiling: Kun.uz maqolasini to'liq ko'chirmang. O'z tahririy xulosangizni yozing, zarur qisqa iqtibosni manbasi bilan bering va asl maqolaga havola qo'ying. Rasmni faqat foydalanishga ruxsat bo'lsa yuklang.

## Ishlaydigan imkoniyatlar

- Bosh sahifa: asosiy, oxirgi va ommabop yangiliklar.
- Kategoriyalar bo'yicha sahifalar va sahifalash.
- Sarlavha, qisqa/to'liq matn, teg va kategoriya bo'yicha qidiruv.
- Yangilikning alohida sahifasi, manba havolasi va ko'rishlar hisoblagichi.
- Izoh qoldirish va admin panelda izohlarni boshqarish.
- Aloqa formasidagi murojaatlarni bazaga saqlash.
- Email obunasini saqlash.
- Rasm yuklash va media fayllarni ko'rsatish.
- Header menyusi, footer bo'limlari va tezkor ticker ma'lumotlar bazasidan to'ldiriladi.

## Tekshirish

```powershell
py manage.py check
py manage.py makemigrations --check --dry-run
py manage.py test core
```

## Muhim

Loyiha hozir lokal ishlab chiqish rejimida (`DEBUG=True`) va SQLite bazasida ishlaydi. Internetga joylashdan oldin `SECRET_KEY`, `DEBUG`, `ALLOWED_HOSTS`, statik/media fayllar va ma'lumotlar bazasi sozlamalarini production muhitiga moslang.
