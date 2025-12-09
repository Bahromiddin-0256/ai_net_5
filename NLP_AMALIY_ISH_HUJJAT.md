# NLP AMALIY ISH - TO'LIQ HUJJAT

## Talaba: Bahromiddin
## Sana: 2025-12-09

---

## 1. TABIIY TILGA QAYTA ISHLOV BERISH (NLP) MAQSADI

**NLP (Natural Language Processing)** - bu sun'iy intellekt va kompyuter lingvistikasi sohasi bo'lib, kompyuterlarning inson tilini tushunishi, tahlil qilishi va ishlab chiqarishi bilan shug'ullanadi.

### Asosiy maqsadlar:

1. **Matnni tushunish** - Kompyuterga inson tilida yozilgan matnni tushunish qobiliyatini berish
2. **Ma'lumot ajratish** - Matndan kerakli ma'lumotlarni topish va ajratish
3. **Grammatik tahlil** - So'zlar va jumlalar tuzilishini tahlil qilish
4. **Ma'no tahlili** - Matn ma'nosini va kontekstini aniqlash
5. **Tarjima va sintez** - Bir tildan ikkinchi tilga tarjima yoki yangi matn yaratish

### Amaliy qo'llanilishi:

- Matn tarjima tizimlari (Google Translate)
- Ovozli yordamchilar (Siri, Alexa)
- Spam filtrlari
- Sentiment tahlil (ijtimoiy tarmoqlarda fikrlarni tahlil qilish)
- Chatbotlar va virtual yordamchilar
- Matn yaratish (ChatGPT, Claude)

---

## 2. TAHLIL BOSQICHLARI

### 2.1 MORFOLOGIK TAHLIL

**Morfologiya** - so'zlarning tuzilishi va shakllanishini o'rganadi.

#### Asosiy komponentlar:

1. **Tokenizatsiya** - Matnni alohida so'zlarga (tokenlarga) ajratish
   - Misol: "Men kitob o'qiyman" → ["Men", "kitob", "o'qiyman"]

2. **Lemmatizatsiya** - So'zning asosiy shaklini (o'zagini) topish
   - Misol: "running" → "run"
   - Misol: "kitoblar" → "kitob"

3. **POS Tagging** - So'z turkumini aniqlash
   - Ot (Noun)
   - Fe'l (Verb)
   - Sifat (Adjective)
   - Ravish (Adverb)
   - va boshqalar

### 2.2 SINTAKTIK TAHLIL

**Sintaksis** - so'zlarning jumlada qanday bog'lanishini o'rganadi.

#### Asosiy komponentlar:

1. **Dependency Parsing** - So'zlar orasidagi grammatik bog'lanishlarni aniqlash
   - Ega (Subject)
   - Kesim (Predicate)
   - To'ldiruvchi (Object)
   - Aniqlovchi (Modifier)

2. **Constituent Parsing** - Jumlaning tarkibiy qismlarini aniqlash
   - Ega guruhi
   - Kesim guruhi
   - To'ldiruvchi guruhi

### 2.3 SEMANTIK TAHLIL

**Semantika** - so'z va jumlalarning ma'nosini o'rganadi.

#### Asosiy komponentlar:

1. **Ma'nodosh so'zlar** (Synonyms) - Bir xil ma'noli so'zlar
   - Misol: "katta" ≈ "ulkan" ≈ "yirik"

2. **Qarama-qarshi so'zlar** (Antonyms) - Qarama-qarshi ma'noli so'zlar
   - Misol: "katta" ↔ "kichik"

3. **Kontekst tahlili** - So'zning gapdagi ma'nosini aniqlash
4. **Named Entity Recognition** - Maxsus nomlarni aniqlash (odam, joy, tashkilot)

---

## 3. DASTUR KODINING TUSHUNTIRILISHI

### 3.1 Ishlatilgan kutubxonalar:

```python
import spacy          # Asosiy NLP kutubxonasi
from nltk.corpus import wordnet  # Ma'nodosh so'zlar uchun
import pandas as pd   # Jadval ko'rinishida natija olish uchun
import re            # Matnni tozalash uchun
```

### 3.2 Asosiy klassning tuzilishi:

```python
class NLPAnalyzer:
    def __init__(self, language='en'):
        # spaCy modelini yuklash
        self.nlp = spacy.load('en_core_web_sm')
```

---

## 4. BOSQICHLAR BO'YICHA BATAFSIL TUSHUNTIRISH

### BOSQICH 1: Matnni tozalash

**Maqsad:** Keraksiz belgilar va ortiqcha bo'shliqlarni olib tashlash

**Kod:**
```python
def clean_text(self, text: str) -> str:
    cleaned = re.sub(r'\s+', ' ', text)  # Bir nechta bo'shliqni bittaga aylantirish
    cleaned = cleaned.strip()             # Bosh va oxirdagi bo'shliqlarni olib tashlash
    return cleaned
```

**Misol:**
- Asl matn: "Bu    matn   ko'p   bo'shliq  bilan!!!"
- Tozalangan: "Bu matn ko'p bo'shliq bilan!!!"

---

### BOSQICH 2: Tokenizatsiya

**Maqsad:** Matnni alohida so'zlarga ajratish

**Kod:**
```python
def tokenize(self, text: str) -> List[str]:
    doc = self.nlp(text)
    tokens = [token.text for token in doc]
    return tokens
```

**Misol:**
- Matn: "The cat sat on the mat."
- Tokenlar: ["The", "cat", "sat", "on", "the", "mat", "."]

---

### BOSQICH 3: Morfologik tahlil

**Maqsad:** Har bir so'zning o'zagi va turkumini aniqlash

**Kod:**
```python
def morphological_analysis(self, text: str) -> pd.DataFrame:
    doc = self.nlp(text)
    for token in doc:
        data = {
            'Token': token.text,           # Asl so'z
            'Lemma': token.lemma_,         # O'zak
            'POS': token.pos_,             # So'z turkumi
            'Tag': token.tag_              # Batafsil teglar
        }
```

**Natija misoli:**

| Token | Lemma | POS | Tavsifi |
|-------|-------|-----|---------|
| The | the | DET | Aniqlovchi |
| cat | cat | NOUN | Ot |
| sat | sit | VERB | Fe'l |
| on | on | ADP | Predlog |
| the | the | DET | Aniqlovchi |
| mat | mat | NOUN | Ot |

---

### BOSQICH 4: Sintaktik tahlil

**Maqsad:** So'zlar orasidagi grammatik bog'lanishlarni aniqlash

**Kod:**
```python
def syntactic_analysis(self, text: str) -> pd.DataFrame:
    doc = self.nlp(text)
    for token in doc:
        data = {
            'Token': token.text,
            'Dep': token.dep_,             # Bog'lanish turi
            'Head': token.head.text,       # Bosh so'z
            'Children': token.children     # Qaram so'zlar
        }
```

**Natija misoli:**

| Token | Dep | Tavsifi | Head | Children |
|-------|-----|---------|------|----------|
| cat | nsubj | Nominal ega | sat | The |
| sat | ROOT | Asosiy fe'l | sat | cat, on |
| on | prep | Predlog | sat | mat |
| mat | pobj | Predlog to'ldiruvchi | on | the |

**Vizual ko'rinish:**
```
        sat (ROOT)
       /   |    \
     cat  on     .
     /     |
   The    mat
           |
          the
```

---

### BOSQICH 5: Semantik tahlil

**Maqsad:** Ma'nodosh so'zlarni topish va ma'no tahlili

**Kod:**
```python
def semantic_analysis(self, text: str) -> Dict:
    for token in doc:
        if token.pos_ in ['NOUN', 'VERB', 'ADJ', 'ADV']:
            synonyms = self.get_synonyms(token.lemma_)
```

**Natija misoli:**

| So'z | O'zak | Ma'nodosh so'zlar |
|------|-------|-------------------|
| quick | quick | fast, rapid, swift, speedy |
| jump | jump | leap, spring, bound, hop |
| lazy | lazy | idle, sluggish, inactive |

---

## 5. DASTURNI ISHGA TUSHIRISH

### 5.1 O'rnatish:

```bash
# 1. Virtual muhit yaratish (ixtiyoriy)
python -m venv venv
source venv/bin/activate  # Linux/Mac
# yoki
venv\Scripts\activate  # Windows

# 2. Kerakli kutubxonalarni o'rnatish
pip install -r requirements.txt

# 3. spaCy modelini yuklab olish
python -m spacy download en_core_web_sm

# 4. NLTK ma'lumotlarini yuklab olish (dastur ichida avtomatik)
```

### 5.2 Ishga tushirish:

```bash
python nlp_analysis.py
```

### 5.3 Natijalar:

Dastur quyidagi fayllarni yaratadi:
1. `nlp_analysis_results.xlsx` - Excel formatida to'liq natijalar
2. `morphological_analysis.csv` - Morfologik tahlil
3. `syntactic_analysis.csv` - Sintaktik tahlil

---

## 6. POS (SO'Z TURKUMI) TEGLARI TUSHUNTIRILISHI

| POS Tegi | O'zbekcha | Inglizcha | Misol |
|----------|-----------|-----------|-------|
| NOUN | Ot | Noun | cat, book, person |
| VERB | Fe'l | Verb | run, jump, think |
| ADJ | Sifat | Adjective | beautiful, quick, good |
| ADV | Ravish | Adverb | quickly, very, well |
| PRON | Olmosh | Pronoun | I, you, he, she |
| DET | Aniqlovchi | Determiner | the, a, an, this |
| ADP | Predlog | Preposition | on, in, at, by |
| NUM | Son | Number | one, two, first |
| CONJ | Bog'lovchi | Conjunction | and, or, but |
| PUNCT | Tinish belgisi | Punctuation | . , ! ? |
| AUX | Yordamchi fe'l | Auxiliary | is, have, will |
| PROPN | Xos ot | Proper Noun | London, John |

---

## 7. DEPENDENCY (BOG'LANISH) TEGLARI TUSHUNTIRILISHI

| Dep Tegi | O'zbekcha | Tushuntirish | Misol |
|----------|-----------|--------------|-------|
| ROOT | Asosiy fe'l | Jumlaning asosiy fe'li | sat |
| nsubj | Nominal ega | Fe'lning egasi | cat sat |
| obj | To'ldiruvchi | To'g'ridan-to'g'ri to'ldiruvchi | read book |
| iobj | Bilvosita to'ldiruvchi | Bilvosita to'ldiruvchi | give him book |
| amod | Sifat aniqlovchi | Otga tegishli sifat | quick fox |
| det | Aniqlovchi | Aniqlovchi | the cat |
| prep | Predlog | Predlog bog'lanishi | on table |
| pobj | Predlog to'ldiruvchi | Predlogga tegishli ot | on table |
| aux | Yordamchi fe'l | Yordamchi fe'l | is running |
| advmod | Ravish aniqlovchi | Fe'lga tegishli ravish | run quickly |
| cc | Bog'lovchi | Bog'lovchi vosita | and, or, but |
| conj | Bog'langan so'z | Bog'lovchi orqali birlashgan | cats and dogs |
| compound | Qo'shma so'z | Qo'shma so'z qismi | New York |

---

## 8. AMALIY MISOLLAR

### Misol 1: Oddiy jumla

**Matn:** "The quick brown fox jumps."

**Morfologik tahlil:**
| Token | Lemma | POS |
|-------|-------|-----|
| The | the | DET |
| quick | quick | ADJ |
| brown | brown | ADJ |
| fox | fox | NOUN |
| jumps | jump | VERB |

**Sintaktik tahlil:**
```
    jumps (ROOT)
      |
     fox (nsubj)
    /   |   \
  The quick brown
```

---

### Misol 2: Murakkab jumla

**Matn:** "Natural language processing helps computers understand human language."

**Asosiy bog'lanishlar:**
- "processing" (ega) → "helps" (fe'l)
- "helps" → "understand" (to'ldiruvchi fe'l)
- "computers" (ega) → "understand"
- "language" (to'ldiruvchi) → "understand"

---

## 9. NLP NING REAL HAYOTDAGI QO'LLANILISHI

### 9.1 Matn tahlili
- **Sentiment Analysis** - Ijtimoiy tarmoqlarda fikrlarni tahlil qilish
- **Topic Modeling** - Matndan asosiy mavzularni aniqlash
- **Text Classification** - Matnlarni kategoriyalarga ajratish

### 9.2 Tarjima
- **Machine Translation** - Avtomatik tarjima (Google Translate)
- **Neural Machine Translation** - Sun'iy neyron tarmoqlar orqali tarjima

### 9.3 Savol-javob tizimlari
- **Chatbots** - Virtual yordamchilar
- **Question Answering** - Savolga javob topish tizimlari
- **Information Extraction** - Ma'lumot ajratish

### 9.4 Ovoz bilan ishlash
- **Speech Recognition** - Ovozni matnga aylantirish
- **Text-to-Speech** - Matnni ovozga aylantirish
- **Voice Assistants** - Ovozli yordamchilar (Siri, Alexa)

---

## 10. NLP DA ISHLATILADIGAN ASOSIY ALGORITMLAR

### 10.1 Klassik usullar:
1. **Bag of Words** - So'zlar sumkasi usuli
2. **TF-IDF** - So'z ahamiyatini aniqlash
3. **N-grams** - So'z ketma-ketliklari

### 10.2 Zamonaviy usullar:
1. **Word2Vec** - So'zlarni vektor ko'rinishga keltirish
2. **BERT** - Bidirectional Encoder Representations from Transformers
3. **GPT** - Generative Pre-trained Transformer
4. **Transformers** - Diqqat mexanizmi (Attention mechanism)

---

## 11. XULOSA

Bu amaliy ishda quyidagilar amalga oshirildi:

1. ✅ NLP ning maqsadi va ahamiyati tushuntirildi
2. ✅ Morfologik tahlil (tokenizatsiya, lemmatizatsiya, POS tagging) amalga oshirildi
3. ✅ Sintaktik tahlil (dependency parsing) amalga oshirildi
4. ✅ Semantik tahlil (ma'nodosh so'zlar) amalga oshirildi
5. ✅ To'liq ishlaydigan Python dasturi yaratildi
6. ✅ Natijalar jadval ko'rinishida taqdim etildi
7. ✅ Barcha bosqichlar batafsil hujjatlashtirildi

### Dasturning afzalliklari:
- To'liq avtomatlashtirilgan tahlil
- Natijalarni Excel va CSV formatida saqlash
- Har bir bosqich alohida ko'rsatilgan
- O'zbek tilida batafsil tushuntirishlar

### Keyingi bosqichlar:
- O'zbek tili uchun maxsus model yaratish
- Ko'proq matnlar bilan ishlash
- Sentiment tahlil qo'shish
- Named Entity Recognition qo'shish
- Web interfeys yaratish

---

## 12. FOYDALANILGAN MANBALAR

1. **spaCy Documentation** - https://spacy.io/
2. **NLTK Documentation** - https://www.nltk.org/
3. **Natural Language Processing with Python** (Book)
4. **Speech and Language Processing** by Jurafsky & Martin
5. **Universal Dependencies** - https://universaldependencies.org/

---

## 13. QISQA LUG'AT

- **NLP** - Natural Language Processing (Tabiiy tilga qayta ishlov berish)
- **Token** - Matnning eng kichik birligi (so'z, belgi)
- **Lemma** - So'zning asosiy shakli (o'zak)
- **POS** - Part of Speech (So'z turkumi)
- **Dependency** - So'zlar orasidagi grammatik bog'lanish
- **Syntax** - So'zlarning jumlada joylashuvi
- **Semantics** - Ma'no va kontekst tahlili
- **Corpus** - Matnlar to'plami
- **WordNet** - Ma'nodosh so'zlar bazasi

---

**Amaliy ish tugallandi!**

Tayyorlovchi: Claude Code
Sana: 2025-12-09
