"""
NLP Tahlil - Amaliy Misollar
Bu faylda turli xil matnlar uchun NLP tahlil misollari keltirilgan
"""

from nlp_analysis import NLPAnalyzer


def example_1_simple_sentence():
    """Misol 1: Oddiy jumla tahlili"""
    print("\n" + "="*80)
    print("MISOL 1: ODDIY JUMLA TAHLILI")
    print("="*80)

    analyzer = NLPAnalyzer(language='en')
    text = "The cat sits on the mat."

    results = analyzer.full_analysis(text)


def example_2_complex_sentence():
    """Misol 2: Murakkab jumla tahlili"""
    print("\n" + "="*80)
    print("MISOL 2: MURAKKAB JUMLA TAHLILI")
    print("="*80)

    analyzer = NLPAnalyzer(language='en')
    text = "The quick brown fox jumps over the lazy dog while the sun shines brightly."

    results = analyzer.full_analysis(text)


def example_3_multiple_sentences():
    """Misol 3: Bir nechta jumla tahlili"""
    print("\n" + "="*80)
    print("MISOL 3: BIR NECHTA JUMLA TAHLILI")
    print("="*80)

    analyzer = NLPAnalyzer(language='en')
    text = """
    Artificial intelligence is transforming the world.
    Machine learning algorithms can learn from data.
    Natural language processing helps computers understand text.
    """

    results = analyzer.full_analysis(text)


def example_4_with_punctuation():
    """Misol 4: Tinish belgilari bilan matn"""
    print("\n" + "="*80)
    print("MISOL 4: TINISH BELGILARI BILAN MATN")
    print("="*80)

    analyzer = NLPAnalyzer(language='en')
    text = "Hello! How are you? I'm fine, thank you. Let's learn NLP together."

    results = analyzer.full_analysis(text)


def example_5_technical_text():
    """Misol 5: Texnik matn tahlili"""
    print("\n" + "="*80)
    print("MISOL 5: TEXNIK MATN TAHLILI")
    print("="*80)

    analyzer = NLPAnalyzer(language='en')
    text = """
    Python is a high-level programming language.
    It supports object-oriented programming paradigm.
    Developers use Python for web development, data science, and artificial intelligence.
    """

    results = analyzer.full_analysis(text)


def example_6_questions():
    """Misol 6: Savol jumlalari tahlili"""
    print("\n" + "="*80)
    print("MISOL 6: SAVOL JUMLALARI TAHLILI")
    print("="*80)

    analyzer = NLPAnalyzer(language='en')
    text = """
    What is natural language processing?
    How does machine learning work?
    Why is artificial intelligence important?
    """

    results = analyzer.full_analysis(text)


def example_7_synonyms_demo():
    """Misol 7: Ma'nodosh so'zlar tahlili"""
    print("\n" + "="*80)
    print("MISOL 7: MA'NODOSH SO'ZLAR TAHLILI")
    print("="*80)

    analyzer = NLPAnalyzer(language='en')

    # Turli so'zlar uchun ma'nodosh so'zlar topish
    words = ['happy', 'big', 'run', 'intelligent', 'beautiful', 'fast']

    print("\nMa'nodosh so'zlar:")
    print("-" * 60)

    for word in words:
        synonyms = analyzer.get_synonyms(word)
        print(f"\n'{word}' uchun ma'nodosh so'zlar:")
        if synonyms:
            print(f"  {', '.join(synonyms[:7])}")
        else:
            print("  Topilmadi")


def example_8_custom_text():
    """Misol 8: O'zingizning matnni tahlil qilish"""
    print("\n" + "="*80)
    print("MISOL 8: O'ZINGIZNING MATNNI TAHLIL QILISH")
    print("="*80)

    analyzer = NLPAnalyzer(language='en')

    print("\nO'zingizning matnni kiriting (tugatish uchun Enter bosing):")
    print("(Misol: I love learning about natural language processing.)")
    print()

    text = input("Matn: ")

    if text.strip():
        results = analyzer.full_analysis(text)
    else:
        print("Matn kiritilmadi!")


def run_all_examples():
    """Barcha misollarni ketma-ket ishga tushirish"""
    print("\n")
    print("="*80)
    print(" " * 20 + "NLP TAHLIL - BARCHA MISOLLAR")
    print("="*80)

    examples = [
        ("Oddiy jumla", example_1_simple_sentence),
        ("Murakkab jumla", example_2_complex_sentence),
        ("Bir nechta jumla", example_3_multiple_sentences),
        ("Tinish belgilari", example_4_with_punctuation),
        ("Texnik matn", example_5_technical_text),
        ("Savol jumlalari", example_6_questions),
        ("Ma'nodosh so'zlar", example_7_synonyms_demo),
    ]

    print("\nQuyidagi misollar mavjud:")
    for i, (name, _) in enumerate(examples, 1):
        print(f"{i}. {name}")
    print("8. O'zingizning matni")
    print("0. Barcha misollar")
    print()

    choice = input("Tanlang (0-8): ")

    if choice == '0':
        for name, func in examples:
            func()
    elif choice == '8':
        example_8_custom_text()
    elif choice.isdigit() and 1 <= int(choice) <= 7:
        examples[int(choice) - 1][1]()
    else:
        print("Noto'g'ri tanlov!")


if __name__ == "__main__":
    run_all_examples()
