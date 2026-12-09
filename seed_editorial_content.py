from core.models import Category, New

ARTICLES = [
    {
        "category": "Texnologiya",
        "title": "Tahlil: sun’iy intellekt kundalik hayotimizni qanday o‘zgartirmoqda?",
        "short_desc": "Sun’iy intellekt matn yozish, tarjima, ta’lim va axborot izlashda yordam bermoqda. Undan samarali foydalanish bilan birga, natijalarni tekshirish va shaxsiy ma’lumotlarni himoyalash ham muhim.",
        "description": """Sun’iy intellekt vositalari kundalik hayotning turli sohalarida qo‘llanmoqda. Ular matn tayyorlash, tarjima qilish, ma’lumotni tartibga solish va yangi g‘oyalarni ishlab chiqishda yordamchi bo‘la oladi. Bunday vositalar to‘g‘ri ishlatilganda vaqtni tejash va murakkab vazifalarni tushunishni osonlashtiradi.

Biroq sun’iy intellekt bergan har bir javobni tayyor haqiqat sifatida qabul qilish to‘g‘ri emas. Tizim ayrim ma’lumotlarni noto‘g‘ri talqin qilishi yoki mavjud bo‘lmagan tafsilotlarni ishonchli ohangda bayon qilishi mumkin. Muhim qarorlar oldidan javobni ishonchli manbalar bilan solishtirish kerak.

Yana bir muhim masala — shaxsiy ma’lumotlar xavfsizligi. Pasport ma’lumotlari, bank kartasi rekvizitlari, maxfiy hujjatlar va parollarni ochiq AI xizmatlariga yubormaslik lozim. Ish yoki o‘qish topshiriqlarida esa vosita yordam berganini yashirmasdan, yakuniy matnni inson o‘zi tekshirishi maqsadga muvofiq.

Mutaxassislik yoki kasbidan qat’i nazar, sun’iy intellekt bilan ishlash ko‘nikmasi tobora foydali bo‘lib bormoqda. Eng to‘g‘ri yondashuv — texnologiyani inson fikrlashining o‘rniga emas, balki uni qo‘llab-quvvatlaydigan vosita sifatida ishlatish.""",
        "tags": "suniy intellekt texnologiya raqamli savodxonlik",
    },
    {
        "category": "Texnologiya",
        "title": "Tahlil: internetdagi akkauntlarni himoya qilishning 6 oddiy qoidasi",
        "short_desc": "Kuchli parol, ikki bosqichli tasdiqlash va shubhali havolalardan ehtiyot bo‘lish onlayn hisoblarni himoyalashning asosiy choralaridandir.",
        "description": """Internetdagi akkauntlar elektron pochta, ijtimoiy tarmoqlar, bank xizmatlari va boshqa ko‘plab kundalik vazifalar bilan bog‘langan. Bitta akkauntga ruxsatsiz kirish boshqa xizmatlar xavfsizligiga ham ta’sir qilishi mumkin. Shu sababli oddiy xavfsizlik odatlarini shakllantirish muhim.

Birinchi qoida — har bir muhim xizmat uchun alohida va uzun parol ishlatish. Bir xil parolni ko‘plab saytlarda qo‘llash xavfni oshiradi. Parollarni eslab qolish qiyin bo‘lsa, ishonchli parol menejeridan foydalanish mumkin.

Ikkinchi qoida — ikki bosqichli tasdiqlashni yoqish. Bu usul parol ma’lum bo‘lib qolgan holatda ham akkauntga kirishni qo‘shimcha tasdiqlash bilan himoyalaydi. Tiklash telefon raqami va elektron pochta manzilining dolzarbligini ham tekshirib turish kerak.

Uchinchi qoida — xabarlardagi havolalarga shoshilmaslik. Bank, yetkazib berish xizmati yoki tanish tashkilot nomidan kelgan xabar ham soxta bo‘lishi mumkin. Havola manzilini tekshiring va shubha tug‘ilsa, xizmatning rasmiy ilovasi yoki saytiga mustaqil kiring.

To‘rtinchi qoida — telefon va kompyuter dasturlarini yangilab borish. Beshinchisi — begona qurilmada akkauntdan chiqishni unutmaslik. Oltinchisi — tasdiqlash kodlari va parollarni hech kimga bermaslik. Xavfsizlik bir martalik sozlama emas, muntazam odatdir.""",
        "tags": "kiberxavfsizlik internet parol xavfsizlik",
    },
    {
        "category": "Iqtisodiyot",
        "title": "Tahlil: oilaviy budjetni rejalashtirish nimadan boshlanadi?",
        "short_desc": "Daromad va xarajatlarni qayd etish, zarur to‘lovlarni ajratish hamda jamg‘arma maqsadini belgilash moliyaviy tartibni yaxshilashga yordam beradi.",
        "description": """Oilaviy budjetni rejalashtirish katta daromadga ega bo‘lish bilangina bog‘liq emas. Eng avvalo, pul qayerdan kelayotgani va qayerga sarflanayotganini tushunish kerak. Buning uchun bir oy davomida barcha tushum va xarajatlarni yozib borish foydali.

Xarajatlarni bir necha guruhga ajratish mumkin: uy-joy va kommunal to‘lovlar, oziq-ovqat, transport, ta’lim, sog‘liq, qarz majburiyatlari hamda kundalik ixtiyoriy xarajatlar. Shunda qaysi yo‘nalish oilaviy mablag‘ning katta qismini olayotgani aniqroq ko‘rinadi.

Keyingi qadam — ustuvorliklarni belgilash. Avval majburiy to‘lovlar va kundalik ehtiyojlar rejalashtiriladi. Imkoniyatga qarab, kutilmagan vaziyatlar uchun alohida jamg‘arma shakllantirish mumkin. Jamg‘arma miqdori oilaning daromadi, majburiyatlari va sharoitiga mos bo‘lishi kerak.

Reja qog‘ozda yoki oddiy elektron jadvalda yuritilishi mumkin. Muhimi, uni muntazam yangilash va oy oxirida reja bilan haqiqiy xarajatlarni solishtirishdir. Budjet oiladagi moliyaviy qarorlarni muhokama qilishga ham yordam beradi.""",
        "tags": "iqtisodiyot budjet moliya jamgarma",
    },
    {
        "category": "Jamiyat",
        "title": "Tahlil: suvni tejash kundalik odatlardan boshlanadi",
        "short_desc": "Uyda suv sarfini kuzatish, nosoz jo‘mraklarni ta’mirlash va sug‘orishda tejamkor usullardan foydalanish resursni asrashga xizmat qiladi.",
        "description": """Suv kundalik turmush, qishloq xo‘jaligi, sanoat va tabiat uchun zarur resursdir. Uni tejash faqat yirik loyihalarga bog‘liq emas: uy va ish joyidagi kundalik odatlar ham umumiy sarfga ta’sir ko‘rsatadi.

Avvalo, suv sizib chiqayotgan jo‘mrak va quvurlarni vaqtida ta’mirlash kerak. Tish yuvish yoki idishlarni tayyorlash jarayonida suvni zarur bo‘lmagan paytda oqizib qo‘ymaslik ham ortiqcha sarfni kamaytiradi. Kir yuvish mashinasi va boshqa maishiy texnikadan yo‘riqnomaga muvofiq foydalanish muhim.

Hovli va bog‘larni sug‘orishda suvning bug‘lanishi kamroq bo‘ladigan vaqtni tanlash, tomchilatib sug‘orish kabi tejamkor usullarni ko‘rib chiqish mumkin. O‘simlik turiga mos sug‘orish tartibi ham suvdan oqilona foydalanishga yordam beradi.

Suvni tejashda jamoaviy yondashuv muhim: xonadon, ta’lim muassasasi, korxona va mahalla darajasida resurs sarfini kuzatish odatga aylanishi kerak. Har bir tejalgan miqdor suvdan mas’uliyatli foydalanish madaniyatining bir qismidir.""",
        "tags": "suv ekologiya jamiyat tejamkorlik",
    },
    {
        "category": "Jamiyat",
        "title": "Tahlil: yoshlar uchun kasb tanlashda diplom bilan birga amaliy ko‘nikma ham muhim",
        "short_desc": "Kasbni tanlashda qiziqish, mehnat bozori talablari va amaliy tajribani birgalikda hisobga olish foydali.",
        "description": """Kasb tanlash — insonning ta’limi va kelajakdagi mehnat faoliyatiga ta’sir qiladigan muhim qarorlardan biri. Bu jarayonda faqat ommabop yo‘nalishga ergashish emas, balki shaxsiy qiziqish, qobiliyat va mavjud imkoniyatlarni ham hisobga olish kerak.

Tanlangan soha haqida dastlabki tasavvur hosil qilish uchun shu yo‘nalishda ishlayotgan mutaxassislar bilan suhbatlashish, ochiq darslarda qatnashish yoki kichik amaliy loyiha bajarish mumkin. Bunday tajriba kasbning kundalik vazifalarini yaxshiroq tushunishga yordam beradi.

Bugungi ko‘plab kasblarda o‘z yo‘nalishiga oid bilim bilan birga muloqot, muammoni hal qilish, jamoada ishlash va raqamli savodxonlik kabi ko‘nikmalar ham asqotadi. Amaliyot, ko‘ngillilik faoliyati va shaxsiy loyihalar o‘rgangan bilimni sinab ko‘rish imkonini beradi.

Kasb tanlash bir martalik qaror bo‘lib qolmasligi kerak. Mehnat bozori va texnologiyalar o‘zgarar ekan, yangi bilimlarni o‘rganish va ko‘nikmalarni yangilash zarur. Eng muhimi, tanlangan yo‘nalishda kichik, ammo izchil qadamlar bilan tajriba to‘plashdir.""",
        "tags": "yoshlar kasb talim bandlik",
    },
    {
        "category": "Dunyo",
        "title": "Tahlil: internetdagi xabar rostligini tekshirishning 5 usuli",
        "short_desc": "Xabar sanasi, birlamchi manba, boshqa nashrlar tasdig‘i va tasvirning kelib chiqishini tekshirish noto‘g‘ri ma’lumot tarqalishining oldini oladi.",
        "description": """Ijtimoiy tarmoqlarda xabarlar tez tarqaladi. Biroq ko‘p ulashilgan yoki hissiyot uyg‘otadigan post avtomatik ravishda ishonchli degani emas. Xabarni boshqalarga yuborishdan oldin bir necha oddiy tekshiruvni bajarish mumkin.

Birinchi usul — xabar qachon e’lon qilinganini tekshirish. Eski voqea yoki surat yangi hodisa sifatida qayta tarqatilishi mumkin. Ikkinchi usul — xabarning asl manbasini topish: muallif, tashkilot yoki rasmiy bayonot ko‘rsatilganmi?

Uchinchi usul — ma’lumotni boshqa mustaqil va ishonchli nashrlar bilan solishtirish. Faqat bitta noma’lum sahifada uchrayotgan da’voga ehtiyotkor munosabatda bo‘lish lozim. To‘rtinchi usul — sarlavha bilan cheklanmay, matnning o‘zini o‘qish. Ba’zan sarlavha mazmunni bo‘rttirib ko‘rsatadi.

Beshinchi usul — surat va videoning kontekstini tekshirish. Tasvir boshqa joy yoki boshqa vaqtda olingan bo‘lishi mumkin. Shubhali materialni tekshirmasdan tarqatmaslik eng to‘g‘ri yo‘ldir.

Axborot savodxonligi har bir foydalanuvchi uchun muhim ko‘nikmaga aylandi. Savol berish, manbani tekshirish va xulosa chiqarishga shoshilmaslik raqamli muhitda mas’uliyatli ishtirok etishga yordam beradi.""",
        "tags": "dunyo axborot media savodxonlik faktcheking",
    },
    {
        "category": "Madaniyat",
        "title": "Tahlil: raqamli davrda kitobxonlik odatini qanday saqlash mumkin?",
        "short_desc": "Mutolaa uchun kichik, muntazam vaqt ajratish va o‘qishga qulay formatni tanlash kitob bilan aloqani uzmaslikka yordam beradi.",
        "description": """Telefon va kompyuter kundalik axborot oqimini tezlashtirdi. Shu bilan birga, uzoq matnni diqqat bilan o‘qishga vaqt ajratish qiyinlashishi mumkin. Kitobxonlik odatini saqlash uchun murakkab reja shart emas — muntazamlik muhim.

Birinchi qadam sifatida kunning ma’lum vaqtida mutolaaga qisqa muddat ajratish mumkin. Dastlab bir necha sahifa o‘qish ham yetarli. O‘qish vaqti ish yoki o‘qish jadvaliga mos tanlansa, odatni davom ettirish osonlashadi.

Kitobni qog‘oz, elektron yoki audio formatda tanlash mumkin. Muhimi, format emas, mazmun bilan muntazam tanishishdir. Qiziqish uyg‘otadigan mavzudan boshlash, o‘qilgan fikrlarni qayd etish va kitob haqida suhbatlashish ham mutolaaga bo‘lgan qiziqishni kuchaytirishi mumkin.

Ota-onalar va ta’lim muassasalari bolalar uchun kitob tanlashda ularning yoshi va qiziqishini hisobga olishi foydali. Birgalikda o‘qish va taassurotlarni muhokama qilish kitobni majburiyat emas, yoqimli mashg‘ulotga aylantiradi.""",
        "tags": "madaniyat kitob mutolaa talim",
    },
    {
        "category": "Sport",
        "title": "Tahlil: jismoniy faollikni odatga aylantirish uchun kichik qadamlar",
        "short_desc": "O‘z imkoniyatiga mos mashg‘ulotni tanlash, yuklamani asta oshirish va dam olishga e’tibor berish muntazam faollikni qo‘llab-quvvatlaydi.",
        "description": """Jismoniy faollik sog‘lom turmush tarzining muhim qismidir. Biroq sport bilan shug‘ullanishni boshlashda murakkab dastur yoki yuqori yuklamadan boshlash shart emas. Eng muhimi — insonning yoshi, tayyorgarligi va sog‘lig‘iga mos faoliyatni tanlash.

Piyoda yurish, velosiped haydash, suzish, raqs yoki jamoaviy sport turlari faollikni kundalik hayotga qo‘shishning turli yo‘llaridir. Qiziqarli mashg‘ulotni tanlash uni davom ettirishni osonlashtiradi. Dastlab qisqa mashg‘ulotlardan boshlash va yuklamani asta-sekin oshirish ma’qul.

Mashg‘ulot oldidan badan qizdirish, undan keyin esa tiklanishga vaqt ajratish kerak. Yetarli uyqu, suv ichish va dam olish ham umumiy jismoniy holatga ta’sir qiladi. Og‘riq yoki noqulaylik paydo bo‘lsa, mashqni to‘xtatib, zarur bo‘lsa tibbiy mutaxassis bilan maslahatlashish lozim.

Sportni faqat natija yoki musobaqa bilan o‘lchamaslik kerak. Muntazam harakat, o‘z holatini kuzatish va xavfsiz mashg‘ulot rejasi uzoq muddatli odat shakllanishiga yordam beradi.""",
        "tags": "sport salomatlik faollik turmush tarzi",
    },
]

created = 0
updated = 0
for data in ARTICLES:
    category = Category.objects.get(name=data["category"])
    title = data["title"]
    obj, was_created = New.objects.update_or_create(
        title=title,
        defaults={
            "category": category,
            "short_desc": data["short_desc"],
            "description": data["description"],
            "tags": data["tags"],
            "source_name": "1news.uz tahririyati — tahliliy material",
            "source_url": "",
            "is_published": True,
        },
    )
    created += int(was_created)
    updated += int(not was_created)

print(f"Yaratildi: {created}; yangilandi: {updated}; jami: {New.objects.filter(is_published=True).count()} ta chop etilgan material.")
