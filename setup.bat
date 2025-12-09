@echo off
REM NLP Tahlil dasturini o'rnatish skripti (Windows)
REM Bu skript barcha kerakli kutubxonalarni o'rnatadi

echo ========================================
echo NLP Tahlil dasturini o'rnatish
echo ========================================
echo.

REM Python versiyasini tekshirish
echo Python versiyasini tekshiryapman...
python --version

if errorlevel 1 (
    echo Xato: Python o'rnatilmagan!
    echo Iltimos, Python 3.7 yoki undan yuqori versiyasini o'rnating.
    pause
    exit /b 1
)

echo.
echo 1. Kerakli kutubxonalarni o'rnatyapman...
pip install -r requirements.txt

if errorlevel 1 (
    echo Xato: Kutubxonalarni o'rnatishda xatolik!
    pause
    exit /b 1
)

echo.
echo 2. spaCy modellarini yuklab olyapman...
echo    - Ingliz tili modeli...
python -m spacy download en_core_web_sm

if errorlevel 1 (
    echo Ogohlantirish: Ingliz tili modelini yuklab olishda xatolik!
    echo Qo'lda o'rnatishga harakat qiling:
    echo python -m spacy download en_core_web_sm
)

echo.
echo 3. NLTK ma'lumotlarini yuklab olyapman...
python -c "import nltk; nltk.download('wordnet', quiet=True); nltk.download('omw-1.4', quiet=True)"

echo.
echo ========================================
echo O'rnatish tugallandi!
echo ========================================
echo.
echo Dasturni ishga tushirish uchun quyidagi buyruqlardan birini bajaring:
echo.
echo   python nlp_analysis.py        # Asosiy dastur
echo   python example_usage.py       # Misollar
echo.
echo Hujjatni o'qish uchun:
echo   type NLP_AMALIY_ISH_HUJJAT.md
echo.
pause
