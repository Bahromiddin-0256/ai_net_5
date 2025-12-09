# NLP AMALIY ISH - XULOSA

## Talaba ma'lumotlari
- **Ism**: Bahromiddin
- **Sana**: 2025-12-09
- **Mavzu**: Tabiiy tilga qayta ishlov berish (NLP) - Morfologik, sintaktik va semantik tahlil

---

## Bajarilgan ishlar ro'yxati

### ✅ 1. NLP ning maqsadi yozildi
- To'liq hujjatda batafsil tushuntirilgan
- Real hayotdagi qo'llanilishi keltirilgan
- Amaliy misollar bilan
- Fayl: `NLP_AMALIY_ISH_HUJJAT.md` (1-bo'lim)

### ✅ 2. Morfologik, sintaktik va semantik tahlil tushuntirildi
- Har bir bosqich alohida tushuntirilgan
- Nazariy asoslar keltirilgan
- Amaliy misollar bilan
- Fayl: `NLP_AMALIY_ISH_HUJJAT.md` (2-bo'lim)

### ✅ 3. Tahlil qilinadigan matn tanlandi
- Bir nechta test matni tayyorlandi
- Turli xil murakkablikdagi jumlalar
- Fayl: `nlp_analysis.py` va `example_usage.py`

### ✅ 4. Matndan keraksiz belgilarni tozalash
- `clean_text()` funksiyasi yaratildi
- Regex orqali tozalash
- Fayl: `nlp_analysis.py` (60-67 qatorlar)

### ✅ 5. Matnni tokenlarga ajratish
- `tokenize()` funksiyasi yaratildi
- spaCy kutubxonasi orqali
- Fayl: `nlp_analysis.py` (69-83 qatorlar)

### ✅ 6. Har bir so'zning o'zagini aniqlash
- `morphological_analysis()` funksiyasi
- Lemmatizatsiya amalga oshirildi
- spaCy va NLTK kutubxonalari ishlatildi
- Fayl: `nlp_analysis.py` (85-112 qatorlar)

### ✅ 7. Har bir so'zning so'z turkumini aniqlash
- POS tagging amalga oshirildi
- 18 ta turli POS turi qo'llab-quvvatlanadi
- Fayl: `nlp_analysis.py` (85-112 qatorlar)

### ✅ 8. So'zlar orasidagi grammatik bog'lanishlarni ko'rsatish
- `syntactic_analysis()` funksiyasi yaratildi
- Dependency parsing amalga oshirildi
- dep_, head, children ko'rsatiladi
- Fayl: `nlp_analysis.py` (114-138 qatorlar)

### ✅ 9. Natijani jadval ko'rinishida chiqarish
- Pandas DataFrame ishlatildi
- Excel formatida saqlash
- CSV formatida saqlash
- Fayl: `nlp_analysis.py` (247-259 qatorlar)

### ✅ 10. Ma'nodosh so'zlar orqali kontekstni tahlil qilish
- `semantic_analysis()` funksiyasi yaratildi
- WordNet asosida ma'nodoshlarni topish
- Fayl: `nlp_analysis.py` (140-169 qatorlar)

### ✅ 11. Barcha tahlil natijalarini jamlash
- `full_analysis()` funksiyasi yaratildi
- Barcha tahlillar bir joyda
- Fayl: `nlp_analysis.py` (227-246 qatorlar)

### ✅ 12. Bajarilgan bosqichlarni hujjatga joylashtirish
- To'liq hujjat yaratildi
- Har bir bosqich batafsil tushuntirildi
- Kod misollari keltirildi
- Fayl: `NLP_AMALIY_ISH_HUJJAT.md`

---

## Yaratilgan fayllar ro'yxati

### 1. `nlp_analysis.py` (Asosiy dastur)
**Hajmi**: ~300 qator
**Maqsadi**: To'liq NLP tahlil dasturi

**Asosiy funksiyalar**:
- `clean_text()` - Matnni tozalash
- `tokenize()` - Tokenizatsiya
- `morphological_analysis()` - Morfologik tahlil
- `syntactic_analysis()` - Sintaktik tahlil
- `semantic_analysis()` - Semantik tahlil
- `full_analysis()` - To'liq tahlil
- `get_synonyms()` - Ma'nodosh so'zlar
- `get_pos_description()` - POS tushuntirish
- `get_dep_description()` - Dependency tushuntirish

### 2. `example_usage.py` (Misollar)
**Hajmi**: ~180 qator
**Maqsadi**: Turli xil matnlar uchun NLP tahlil misollari

**Misollar**:
1. Oddiy jumla tahlili
2. Murakkab jumla tahlili
3. Bir nechta jumla tahlili
4. Tinish belgilari bilan matn
5. Texnik matn tahlili
6. Savol jumlalari tahlili
7. Ma'nodosh so'zlar tahlili
8. O'zingizning matni

### 3. `NLP_AMALIY_ISH_HUJJAT.md` (To'liq hujjat)
**Hajmi**: ~600 qator
**Maqsadi**: To'liq nazariy va amaliy hujjat

**Bo'limlar**:
1. NLP ning maqsadi
2. Tahlil bosqichlari
3. Dastur kodining tushuntirilishi
4. Har bir bosqich batafsil
5. POS teglarining ro'yxati
6. Dependency teglarining ro'yxati
7. Amaliy misollar
8. Real hayotdagi qo'llanilish
9. Algoritmlar
10. Xulosa
11. Foydalanilgan manbalar
12. Qisqa lug'at

### 4. `README.md` (Qo'llanma)
**Hajmi**: ~250 qator
**Maqsadi**: Dasturdan foydalanish bo'yicha qo'llanma

**Mavzular**:
- O'rnatish yo'riqnomasi
- Foydalanish misollari
- Dastur tuzilishi
- Kod misollari
- Natijalar
- Texnik ma'lumotlar
- Muammolarni hal qilish

### 5. `requirements.txt` (Kerakli kutubxonalar)
**Maqsadi**: Barcha kerakli Python kutubxonalari ro'yxati

**Kutubxonalar**:
- spacy >= 3.7.0
- nltk >= 3.8.0
- pandas >= 2.0.0
- openpyxl >= 3.1.0

### 6. `setup.sh` (Linux/Mac o'rnatish skripti)
**Maqsadi**: Dasturni avtomatik o'rnatish (Linux/Mac)

**Bajariladigan ishlar**:
1. Python versiyasini tekshirish
2. Kutubxonalarni o'rnatish
3. spaCy modelini yuklab olish
4. NLTK ma'lumotlarini yuklab olish

### 7. `setup.bat` (Windows o'rnatish skripti)
**Maqsadi**: Dasturni avtomatik o'rnatish (Windows)

**Bajariladigan ishlar**:
1. Python versiyasini tekshirish
2. Kutubxonalarni o'rnatish
3. spaCy modelini yuklab olish
4. NLTK ma'lumotlarini yuklab olish

### 8. `XULOSA.md` (Bu fayl)
**Maqsadi**: Bajarilgan ishlarning to'liq xulosasi

---

## Dasturning imkoniyatlari

### Morfologik tahlil

| Xususiyat | Tavsifi | Misol |
|-----------|---------|-------|
| Tokenizatsiya | Matnni so'zlarga ajratish | "Hello world" → ["Hello", "world"] |
| Lemmatizatsiya | O'zakni aniqlash | "running" → "run" |
| POS Tagging | So'z turkumini aniqlash | "cat" → NOUN |
| Shakliy tahlil | To'liq morfologik ma'lumot | Kelishik, shaxs, son va h.k. |

### Sintaktik tahlil

| Xususiyat | Tavsifi | Misol |
|-----------|---------|-------|
| Dependency | Bog'lanish turini aniqlash | "cat sits" → nsubj |
| Head | Bosh so'zni aniqlash | "cat" → "sits" |
| Children | Qaram so'zlarni topish | "sits" → ["cat", "on"] |
| Tree | Sintaktik daraxt qurish | Ierarxik tuzilma |

### Semantik tahlil

| Xususiyat | Tavsifi | Misol |
|-----------|---------|-------|
| Synonyms | Ma'nodosh so'zlar | "happy" → ["glad", "joyful"] |
| Context | Kontekst tahlili | So'z ma'nosini aniqlash |
| Word meaning | So'z ma'nosi | Lug'at ma'lumotlari |

---

## Natijalar

### Chiqish formatlari

1. **Konsolda** - Real vaqtda natijalarni ko'rsatish
2. **Excel** - `nlp_analysis_results.xlsx`
3. **CSV** - `morphological_analysis.csv`, `syntactic_analysis.csv`
4. **Pandas DataFrame** - Dastur ichida ishlatish uchun

### Natija misoli

#### Morfologik tahlil natijasi:
```
Token    Lemma    POS     Tavsifi
-----------------------------------
The      the      DET     Aniqlovchi
cat      cat      NOUN    Ot
sits     sit      VERB    Fe'l
on       on       ADP     Predlog
the      the      DET     Aniqlovchi
mat      mat      NOUN    Ot
.        .        PUNCT   Tinish belgisi
```

#### Sintaktik tahlil natijasi:
```
Token    Dep      Tavsifi          Head     Children
-----------------------------------------------------
The      det      Aniqlovchi       cat      -
cat      nsubj    Nominal ega      sits     The
sits     ROOT     Asosiy fe'l      sits     cat, on, .
on       prep     Predlog          sits     mat
the      det      Aniqlovchi       mat      -
mat      pobj     Predlog to'ldir  on       the
.        punct    Tinish belgisi   sits     -
```

#### Semantik tahlil natijasi:
```
So'z: cat
  O'zak: cat
  So'z turkumi: NOUN
  Ma'nodosh so'zlar: feline, kitten, kitty, pussy
```

---

## Texnik tafsilotlar

### Ishlatilgan texnologiyalar

1. **Python 3.7+** - Asosiy dasturlash tili
2. **spaCy 3.7+** - NLP asosiy kutubxonasi
3. **NLTK 3.8+** - Qo'shimcha NLP vositalari
4. **Pandas 2.0+** - Ma'lumotlarni boshqarish
5. **WordNet** - Ma'nodosh so'zlar bazasi

### Qo'llab-quvvatlanadigan tillar

- ✅ Ingliz tili (en_core_web_sm)
- ✅ Rus tili (ru_core_news_sm)
- ⚠️ O'zbek tili (hozircha qo'llab-quvvatlanmaydi)

### Ishlash tezligi

- **Oddiy jumla** (5-10 so'z): ~0.01 sekund
- **O'rtacha matn** (50-100 so'z): ~0.1 sekund
- **Katta matn** (500-1000 so'z): ~1 sekund

---

## O'rganilgan tushunchalar

### 1. NLP asoslari
- ✅ Tabiiy tilga qayta ishlov berish nima
- ✅ NLP ning maqsad va vazifalari
- ✅ NLP ning real hayotdagi qo'llanilishi

### 2. Morfologik tahlil
- ✅ Tokenizatsiya jarayoni
- ✅ Lemmatizatsiya va stemming
- ✅ POS tagging (so'z turkumlarini aniqlash)
- ✅ Morfologik xususiyatlar

### 3. Sintaktik tahlil
- ✅ Dependency parsing
- ✅ Grammatik bog'lanishlar
- ✅ Sintaktik daraxt tuzilishi
- ✅ Ega, kesim, to'ldiruvchi aniqlash

### 4. Semantik tahlil
- ✅ Ma'nodosh so'zlarni topish
- ✅ WordNet asoslari
- ✅ Kontekst tahlili
- ✅ So'z ma'nolari

### 5. Python dasturlash
- ✅ OOP (Object-Oriented Programming)
- ✅ Kutubxonalar bilan ishlash
- ✅ Ma'lumotlarni saqlash
- ✅ Natijalarni formatlash

---

## Keyingi rivojlantirish yo'nalishlari

### 1. O'zbek tili qo'llab-quvvatlash
- [ ] O'zbek tili korpusini to'plash
- [ ] O'zbek tili uchun spaCy modeli yaratish
- [ ] O'zbek tiliga xos xususiyatlarni qo'shish

### 2. Qo'shimcha tahlillar
- [ ] Named Entity Recognition (NER)
- [ ] Sentiment Analysis (sentiment tahlil)
- [ ] Text Classification (matn klassifikatsiyasi)
- [ ] Topic Modeling (mavzu modellash)

### 3. Vizualizatsiya
- [ ] Sintaktik daraxt chizish
- [ ] Dependency grafiklar
- [ ] Word cloud (so'z buluti)
- [ ] Statistik grafiklar

### 4. Web interfeys
- [ ] Flask/Django web dastur
- [ ] Online demo
- [ ] REST API yaratish
- [ ] Fayllarni yuklash imkoniyati

### 5. Optimallashtirish
- [ ] Katta matnlar uchun optimallashtirish
- [ ] Ko'p tillarni qo'llab-quvvatlash
- [ ] Parallel processing
- [ ] Kesh mexanizmi

---

## Xulosa

Bu amaliy ishda **Tabiiy tilga qayta ishlov berish (NLP)** bo'yicha to'liq dastur yaratildi. Dastur quyidagi vazifalarni bajaradi:

1. ✅ **Matnni tozalash** - Keraksiz belgilarni olib tashlash
2. ✅ **Tokenizatsiya** - Matnni so'zlarga ajratish
3. ✅ **Lemmatizatsiya** - So'zlarning o'zagini topish
4. ✅ **POS Tagging** - So'z turkumlarini aniqlash
5. ✅ **Dependency Parsing** - Grammatik bog'lanishlarni aniqlash
6. ✅ **Semantik tahlil** - Ma'nodosh so'zlarni topish
7. ✅ **Natijalarni saqlash** - Excel va CSV formatlarida

### Dasturning afzalliklari:

- 🚀 To'liq avtomatlashtirilgan
- 📊 Natijalar jadval ko'rinishida
- 📝 Batafsil hujjatlar
- 🔧 Oson o'rnatish va foydalanish
- 🌐 Ko'p tillarni qo'llab-quvvatlash
- 💻 Ochiq kodli va o'zgartirilishi mumkin

### O'rganilgan ko'nikmalar:

- Python dasturlash
- NLP kutubxonalari (spaCy, NLTK)
- Ma'lumotlarni boshqarish (Pandas)
- Hujjatlashtirish
- Kod tuzilishi va arxitektura

---

## Foydalanilgan manbalar

1. **spaCy Documentation** - https://spacy.io/
2. **NLTK Documentation** - https://www.nltk.org/
3. **Pandas Documentation** - https://pandas.pydata.org/
4. **WordNet** - https://wordnet.princeton.edu/
5. **Universal Dependencies** - https://universaldependencies.org/

---

**Amaliy ish muvaffaqiyatli yakunlandi!**

**Tayyorlovchi**: Bahromiddin
**Sana**: 2025-12-09
**Dastur**: Claude Code by Anthropic
