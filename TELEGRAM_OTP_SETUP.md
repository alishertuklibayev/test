# 1news.uz — Telegram OTP sozlash

## 1. Alohida Telegram bot yarating
1. Telegram'da rasmiy @BotFather botini oching.
2. /newbot buyrug'ini yuboring.
3. Bot nomi va oxiri `bot` bilan tugaydigan username tanlang.
4. BotFather bergan tokenni maxfiy saqlang. Uni chatga yoki GitHub'ga yubormang.

Bu loyiha uchun alohida bot ishlating. Boshqa loyiha botining tokenini qayta ishlatmang: ikkita polling dasturi bir botni boshqarsa, Telegram update'lari to'qnashadi.

## 2. Maxfiy sozlamalarni kiriting
Loyiha ildizidagi `.env.example` faylidan nusxa olib, nusxasini `.env` deb nomlang. `.env` Git tomonidan e'tiborga olinmaydi.

Quyidagi qiymatlarni o'zingizning BotFather ma'lumotlaringiz bilan almashtiring:

```env
TELEGRAM_BOT_TOKEN=BOTFATHER_BERGAN_TOKEN
TELEGRAM_BOT_USERNAME=bot_username
```

Username oldiga @ belgisini yozmang. Tokenni hech kimga yubormang.

## 3. Ikki dasturni ishga tushiring
PyCharm'da ikkita terminal oching.

Birinchi terminal — Django sayti:

```powershell
.\venv\Scripts\python.exe manage.py runserver
```

Ikkinchi terminal — Telegram bot:

```powershell
.\venv\Scripts\python.exe run_telegram_bot.py
```

Bot terminali ochiq turishi kerak. Bu lokal sinov uchun polling rejimi.

## 4. OTP ni sinash
1. Saytda yangi foydalanuvchi yarating yoki mavjud foydalanuvchi bilan kiring.
2. Shaxsiy kabinetdagi **Telegramni ulash** tugmasini bosing.
3. Telegram bot ochilganda **Start** tugmasini bosing.
4. Bot hisobingiz Telegram'ga ulanganini tasdiqlaydi.
5. Saytdan chiqing.
6. Qayta login qiling: foydalanuvchi nomi va parolni kiriting.
7. 6 xonali OTP kod Telegram botdan keladi. Saytdagi OTP sahifasiga kodni kiriting.

OTP 5 daqiqa amal qiladi, qayta yuborish oralig'i 45 soniya, xato kiritish limiti 5 urinish.

## Eslatma
Bot tokeni kiritilmaguncha yoki bot polling dasturi ishga tushmaguncha Telegram xabarlari yuborilmaydi. Telegram hisobini ulash uchun foydalanuvchi avval bot bilan /start orqali muloqotni boshlashi kerak.
