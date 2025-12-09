#!/bin/bash

# NLP Tahlil dasturini o'rnatish skripti
# Bu skript barcha kerakli kutubxonalarni o'rnatadi

echo "========================================"
echo "NLP Tahlil dasturini o'rnatish"
echo "========================================"
echo ""

# Python versiyasini tekshirish
echo "Python versiyasini tekshiryapman..."
python3 --version

if [ $? -ne 0 ]; then
    echo "Xato: Python 3 o'rnatilmagan!"
    echo "Iltimos, Python 3.7 yoki undan yuqori versiyasini o'rnating."
    exit 1
fi

echo ""
echo "1. Kerakli kutubxonalarni o'rnatyapman..."
pip install -r requirements.txt

if [ $? -ne 0 ]; then
    echo "Xato: Kutubxonalarni o'rnatishda xatolik!"
    exit 1
fi

echo ""
echo "2. spaCy modellarini yuklab olyapman..."
echo "   - Ingliz tili modeli..."
python3 -m spacy download en_core_web_sm

if [ $? -ne 0 ]; then
    echo "Ogohlantirish: Ingliz tili modelini yuklab olishda xatolik!"
    echo "Qo'lda o'rnatishga harakat qiling:"
    echo "python3 -m spacy download en_core_web_sm"
fi

echo ""
echo "3. NLTK ma'lumotlarini yuklab olyapman..."
python3 -c "import nltk; nltk.download('wordnet', quiet=True); nltk.download('omw-1.4', quiet=True)"

echo ""
echo "========================================"
echo "O'rnatish tugallandi!"
echo "========================================"
echo ""
echo "Dasturni ishga tushirish uchun quyidagi buyruqlardan birini bajaring:"
echo ""
echo "  python3 nlp_analysis.py        # Asosiy dastur"
echo "  python3 example_usage.py       # Misollar"
echo ""
echo "Hujjatni o'qish uchun:"
echo "  cat NLP_AMALIY_ISH_HUJJAT.md"
echo ""
