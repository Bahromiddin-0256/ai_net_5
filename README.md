# NLP Tahlil Dasturi

Tabiiy tilga qayta ishlov berish (NLP) bo'yicha amaliy ish. Bu dastur matnni to'liq tahlil qiladi: morfologik, sintaktik va semantik tahlillarni amalga oshiradi.

## Xususiyatlar

- ✅ **Morfologik tahlil**: Tokenizatsiya, lemmatizatsiya, POS tagging
- ✅ **Sintaktik tahlil**: Dependency parsing, grammatik bog'lanishlar
- ✅ **Semantik tahlil**: Ma'nodosh so'zlar, kontekst tahlili
- ✅ **Natijalarni saqlash**: Excel va CSV formatlarida
- ✅ **Batafsil hujjat**: O'zbek tilida to'liq tushuntirishlar

## O'rnatish

### 1. Repositoriyani klonlash

```bash
cd ai_net_5
```

### 2. Virtual muhit yaratish (tavsiya etiladi)

```bash
# Linux/Mac
python3 -m venv venv
source venv/bin/activate

# Windows
python -m venv venv
venv\Scripts\activate
```

### 3. Kerakli kutubxonalarni o'rnatish

```bash
pip install -r requirements.txt
```

### 4. spaCy tillar modelini yuklab olish

```bash
# Ingliz tili uchun
python -m spacy download en_core_web_sm

# Rus tili uchun (ixtiyoriy)
python -m spacy download ru_core_news_sm
```

## Foydalanish

### Asosiy dastur

Asosiy NLP tahlil dasturini ishga tushirish:

```bash
python nlp_analysis.py
```

Bu dastur quyidagi fayllarni yaratadi:
- `nlp_analysis_results.xlsx` - To'liq natijalar (Excel)
- `morphological_analysis.csv` - Morfologik tahlil
- `syntactic_analysis.csv` - Sintaktik tahlil

### Misollar

Turli xil misollarni ko'rish uchun:

```bash
python example_usage.py
```

Bu dastur quyidagi misollarni taqdim etadi:
1. Oddiy jumla tahlili
2. Murakkab jumla tahlili
3. Bir nechta jumla tahlili
4. Tinish belgilari bilan matn
5. Texnik matn tahlili
6. Savol jumlalari tahlili
7. Ma'nodosh so'zlar tahlili
8. O'zingizning matni

## Dastur tuzilishi

```
ai_net_5/
├── nlp_analysis.py              # Asosiy dastur
├── example_usage.py             # Misollar
├── requirements.txt             # Kerakli kutubxonalar
├── NLP_AMALIY_ISH_HUJJAT.md    # To'liq hujjat
├── README.md                    # Bu fayl
└── natijalar/
    ├── nlp_analysis_results.xlsx
    ├── morphological_analysis.csv
    └── syntactic_analysis.csv
```

## Koddan foydalanish

### Oddiy misol

```python
from nlp_analysis import NLPAnalyzer

# NLP tahlilchini yaratish
analyzer = NLPAnalyzer(language='en')

# Matnni tahlil qilish
text = "The quick brown fox jumps over the lazy dog."
results = analyzer.full_analysis(text)

# Natijalarni ko'rish
print(results['morphological'])  # Morfologik tahlil
print(results['syntactic'])       # Sintaktik tahlil
print(results['semantic'])        # Semantik tahlil
```

### Faqat morfologik tahlil

```python
analyzer = NLPAnalyzer(language='en')
text = "Natural language processing is amazing."

# Faqat morfologik tahlil
morpho_df = analyzer.morphological_analysis(text)
print(morpho_df)
```

### Faqat sintaktik tahlil

```python
analyzer = NLPAnalyzer(language='en')
text = "The cat sits on the mat."

# Faqat sintaktik tahlil
syntax_df = analyzer.syntactic_analysis(text)
print(syntax_df)
```

### Ma'nodosh so'zlarni topish

```python
analyzer = NLPAnalyzer(language='en')

# Ma'nodosh so'zlar
synonyms = analyzer.get_synonyms('happy')
print(f"Ma'nodosh so'zlar: {synonyms}")
```

## Natijalar

### Morfologik tahlil natijasi

| Token | Lemma (O'zak) | POS | Tavsifi |
|-------|---------------|-----|---------|
| The | the | DET | Aniqlovchi |
| cat | cat | NOUN | Ot |
| sits | sit | VERB | Fe'l |
| on | on | ADP | Predlog |

### Sintaktik tahlil natijasi

| Token | Dep | Tavsifi | Head | Children |
|-------|-----|---------|------|----------|
| cat | nsubj | Nominal ega | sits | The |
| sits | ROOT | Asosiy fe'l | sits | cat, on |
| on | prep | Predlog | sits | mat |

### Semantik tahlil natijasi

```
So'z: happy
  O'zak: happy
  So'z turkumi: ADJ
  Ma'nodosh so'zlar: glad, joyful, pleased, cheerful, content
```

## Texnik ma'lumotlar

### Ishlatilgan kutubxonalar

- **spaCy 3.7+** - Asosiy NLP kutubxonasi
- **NLTK 3.8+** - WordNet va boshqa NLP vositalari
- **Pandas 2.0+** - Ma'lumotlarni boshqarish
- **openpyxl 3.1+** - Excel fayllari bilan ishlash

### Qo'llab-quvvatlanadigan tillar

- **Ingliz tili** (en_core_web_sm) - To'liq qo'llab-quvvatlanadi
- **Rus tili** (ru_core_news_sm) - To'liq qo'llab-quvvatlanadi
- **Boshqa tillar** - spaCy modellarini o'rnatish orqali

### Tizim talablari

- Python 3.7+
- 2GB RAM (minimal)
- 500MB disk bo'sh joy

## Hujjatlar

To'liq hujjat `NLP_AMALIY_ISH_HUJJAT.md` faylida mavjud. Bu hujjatda quyidagilar keltirilgan:

1. NLP ning maqsadi va ahamiyati
2. Morfologik, sintaktik va semantik tahlil tushuntirilishi
3. Dastur kodining batafsil tushuntirilishi
4. POS va Dependency teglarining to'liq ro'yxati
5. Amaliy misollar
6. NLP ning real hayotdagi qo'llanilishi
7. Foydalanilgan algoritmlar
8. Qisqa lug'at

## Muammolarni hal qilish

### spaCy modelini yuklab olishda xato

```bash
# Agar xato bo'lsa, to'g'ridan-to'g'ri o'rnating
pip install https://github.com/explosion/spacy-models/releases/download/en_core_web_sm-3.7.0/en_core_web_sm-3.7.0.tar.gz
```

### NLTK ma'lumotlarini yuklab olishda xato

```python
import nltk
nltk.download('wordnet')
nltk.download('omw-1.4')
```

### Encoding xatosi (Windows)

Agar Windows da CSV fayllarni ochishda muammo bo'lsa, Excel da "Get Data" -> "From Text/CSV" dan foydalaning va encoding ni UTF-8 qilib tanlang.

## Keyingi bosqichlar

- [ ] O'zbek tili uchun maxsus model yaratish
- [ ] Sentiment tahlil qo'shish
- [ ] Named Entity Recognition qo'shish
- [ ] Web interfeys yaratish (Flask/Django)
- [ ] Ko'proq vizualizatsiya qo'shish
- [ ] Matn generatsiya qo'shish

## Mualliflar

- **Talaba**: Bahromiddin
- **Sana**: 2025-12-09
- **Kurs**: AI va NLP asoslari

## Litsenziya

Bu loyiha o'quv maqsadlari uchun yaratilgan.

## Aloqa

Savollar va takliflar uchun GitHub Issues dan foydalaning.

---

**Muvaffaqiyatli tahlillar!** 🚀
