"""
NLP (Natural Language Processing) - Tabiiy tilga qayta ishlov berish
Amaliy ish: Morfologik, sintaktik va semantik tahlil

Dastur maqsadi: Matnni to'liq tahlil qilish va grammatik tuzilishini aniqlash
"""

import spacy
from nltk.corpus import wordnet
import nltk
import pandas as pd
from typing import List, Dict
import re

# NLTK ma'lumotlarini yuklab olish
try:
    nltk.download('wordnet', quiet=True)
    nltk.download('omw-1.4', quiet=True)
except:
    pass


class NLPAnalyzer:
    """NLP tahlil qiluvchi klass"""

    def __init__(self, language='en'):
        """
        Boshlang'ich sozlash
        language: 'en' (English), 'ru' (Russian) yoki boshqa tillar
        """
        if language == 'en':
            try:
                self.nlp = spacy.load('en_core_web_sm')
            except:
                print("spaCy modelini yuklab olish kerak:")
                print("python -m spacy download en_core_web_sm")
                raise
        elif language == 'ru':
            try:
                self.nlp = spacy.load('ru_core_news_sm')
            except:
                print("spaCy modelini yuklab olish kerak:")
                print("python -m spacy download ru_core_news_sm")
                raise
        else:
            raise ValueError(f"Til qo'llab-quvvatlanmaydi: {language}")

        self.language = language

    def clean_text(self, text: str) -> str:
        """
        1-BOSQICH: Matnni tozalash
        Keraksiz belgilarni olib tashlash
        """
        print("\n" + "="*60)
        print("1-BOSQICH: MATNNI TOZALASH")
        print("="*60)
        print(f"Asl matn: {text}")

        # Ortiqcha bo'shliqlarni tozalash
        cleaned = re.sub(r'\s+', ' ', text)
        cleaned = cleaned.strip()

        print(f"Tozalangan matn: {cleaned}")
        return cleaned

    def tokenize(self, text: str) -> List[str]:
        """
        2-BOSQICH: Tokenizatsiya
        Matnni so'zlarga ajratish
        """
        print("\n" + "="*60)
        print("2-BOSQICH: TOKENIZATSIYA (SO'ZLARGA AJRATISH)")
        print("="*60)

        doc = self.nlp(text)
        tokens = [token.text for token in doc]

        print(f"Tokenlar soni: {len(tokens)}")
        print(f"Tokenlar: {tokens}")

        return tokens

    def morphological_analysis(self, text: str) -> pd.DataFrame:
        """
        3-BOSQICH: MORFOLOGIK TAHLIL
        - Lemmatizatsiya (o'zakni aniqlash)
        - POS tagging (so'z turkumini aniqlash)
        """
        print("\n" + "="*60)
        print("3-BOSQICH: MORFOLOGIK TAHLIL")
        print("="*60)

        doc = self.nlp(text)

        morpho_data = []
        for token in doc:
            morpho_data.append({
                'Token': token.text,
                'Lemma (O\'zak)': token.lemma_,
                'POS (So\'z turkumi)': token.pos_,
                'POS tavsifi': self.get_pos_description(token.pos_),
                'Tag (Batafsil)': token.tag_,
                'Shakliy xususiyat': token.morph
            })

        df = pd.DataFrame(morpho_data)
        print("\nMorfologik tahlil natijalari:")
        print(df.to_string(index=False))

        return df

    def syntactic_analysis(self, text: str) -> pd.DataFrame:
        """
        4-BOSQICH: SINTAKTIK TAHLIL
        Grammatik bog'lanishlarni aniqlash
        """
        print("\n" + "="*60)
        print("4-BOSQICH: SINTAKTIK TAHLIL (DEPENDENCY PARSING)")
        print("="*60)

        doc = self.nlp(text)

        syntax_data = []
        for token in doc:
            syntax_data.append({
                'Token': token.text,
                'Dep (Bog\'lanish)': token.dep_,
                'Dep tavsifi': self.get_dep_description(token.dep_),
                'Head (Bosh so\'z)': token.head.text,
                'Head POS': token.head.pos_,
                'Children (Qaram so\'zlar)': ', '.join([child.text for child in token.children])
            })

        df = pd.DataFrame(syntax_data)
        print("\nSintaktik tahlil natijalari:")
        print(df.to_string(index=False))

        return df

    def semantic_analysis(self, text: str) -> Dict:
        """
        5-BOSQICH: SEMANTIK TAHLIL
        Ma'nodosh so'zlarni topish (WordNet orqali)
        """
        print("\n" + "="*60)
        print("5-BOSQICH: SEMANTIK TAHLIL (MA'NODOSH SO'ZLAR)")
        print("="*60)

        doc = self.nlp(text)
        semantic_data = {}

        for token in doc:
            # Faqat ot, fe'l, sifat va ravishlarga e'tibor qaratamiz
            if token.pos_ in ['NOUN', 'VERB', 'ADJ', 'ADV']:
                synonyms = self.get_synonyms(token.lemma_)
                if synonyms:
                    semantic_data[token.text] = {
                        'lemma': token.lemma_,
                        'pos': token.pos_,
                        'synonyms': synonyms[:5]  # Birinchi 5 ta sinonim
                    }

        print("\nSemantik tahlil natijalari:")
        for word, data in semantic_data.items():
            print(f"\nSo'z: {word}")
            print(f"  O'zak: {data['lemma']}")
            print(f"  So'z turkumi: {data['pos']}")
            print(f"  Ma'nodosh so'zlar: {', '.join(data['synonyms']) if data['synonyms'] else 'topilmadi'}")

        return semantic_data

    def get_synonyms(self, word: str) -> List[str]:
        """WordNet orqali ma'nodosh so'zlarni topish"""
        synonyms = set()

        for syn in wordnet.synsets(word):
            for lemma in syn.lemmas():
                synonym = lemma.name().replace('_', ' ')
                if synonym.lower() != word.lower():
                    synonyms.add(synonym)

        return list(synonyms)

    def get_pos_description(self, pos: str) -> str:
        """POS teglarini tushuntirish"""
        descriptions = {
            'NOUN': 'Ot (Noun)',
            'VERB': 'Fe\'l (Verb)',
            'ADJ': 'Sifat (Adjective)',
            'ADV': 'Ravish (Adverb)',
            'PRON': 'Olmosh (Pronoun)',
            'DET': 'Aniqlovchi (Determiner)',
            'ADP': 'Predlog (Preposition)',
            'NUM': 'Son (Number)',
            'CONJ': 'Bog\'lovchi (Conjunction)',
            'CCONJ': 'Bog\'lovchi (Coordinating Conjunction)',
            'SCONJ': 'Bog\'lovchi (Subordinating Conjunction)',
            'PUNCT': 'Tinish belgisi (Punctuation)',
            'AUX': 'Yordamchi fe\'l (Auxiliary)',
            'INTJ': 'Undov (Interjection)',
            'PROPN': 'Xos ot (Proper Noun)',
            'PART': 'Yuklama (Particle)',
            'SYM': 'Simvol (Symbol)',
            'X': 'Boshqa (Other)'
        }
        return descriptions.get(pos, pos)

    def get_dep_description(self, dep: str) -> str:
        """Dependency teglarini tushuntirish"""
        descriptions = {
            'ROOT': 'Asosiy fe\'l',
            'nsubj': 'Nominal ega',
            'obj': 'To\'ldiruvchi',
            'iobj': 'Bilvosita to\'ldiruvchi',
            'amod': 'Sifat aniqlovchi',
            'det': 'Aniqlovchi',
            'prep': 'Predlog',
            'pobj': 'Predlog to\'ldiruvchi',
            'aux': 'Yordamchi fe\'l',
            'advmod': 'Ravish aniqlovchi',
            'cc': 'Bog\'lovchi',
            'conj': 'Bog\'langan so\'z',
            'punct': 'Tinish belgisi',
            'poss': 'Egalik',
            'compound': 'Qo\'shma so\'z',
            'nummod': 'Raqamli aniqlovchi',
            'case': 'Kelishik belgisi',
            'mark': 'Belgilovchi',
            'acl': 'Qisqargan aniqlovchi gap',
            'appos': 'Qo\'shimcha',
            'advcl': 'Ravish ergash gap'
        }
        return descriptions.get(dep, dep)

    def full_analysis(self, text: str):
        """Barcha tahlillarni birga amalga oshirish"""
        print("\n" + "="*80)
        print("NLP TO'LIQ TAHLIL")
        print("="*80)
        print(f"Tahlil qilinadigan matn: {text}")

        # Matnni tozalash
        cleaned_text = self.clean_text(text)

        # Tokenizatsiya
        tokens = self.tokenize(cleaned_text)

        # Morfologik tahlil
        morpho_df = self.morphological_analysis(cleaned_text)

        # Sintaktik tahlil
        syntax_df = self.syntactic_analysis(cleaned_text)

        # Semantik tahlil
        semantic_data = self.semantic_analysis(cleaned_text)

        # Umumiy natijalar
        print("\n" + "="*80)
        print("YAKUNIY NATIJALAR")
        print("="*80)

        return {
            'cleaned_text': cleaned_text,
            'tokens': tokens,
            'morphological': morpho_df,
            'syntactic': syntax_df,
            'semantic': semantic_data
        }


def main():
    """Asosiy funksiya"""

    # NLP tahlilchini yaratish (Ingliz tili uchun)
    analyzer = NLPAnalyzer(language='en')

    # Test matni
    text = """
    The quick brown fox jumps over the lazy dog.
    Natural language processing is a fascinating field of artificial intelligence.
    It helps computers understand and analyze human language.
    """

    # To'liq tahlil
    results = analyzer.full_analysis(text)

    # Natijalarni faylga saqlash
    print("\n" + "="*80)
    print("NATIJALARNI SAQLASH")
    print("="*80)

    # Excel faylga saqlash
    with pd.ExcelWriter('nlp_analysis_results.xlsx') as writer:
        results['morphological'].to_excel(writer, sheet_name='Morfologik', index=False)
        results['syntactic'].to_excel(writer, sheet_name='Sintaktik', index=False)

    print("Natijalar 'nlp_analysis_results.xlsx' fayliga saqlandi")

    # CSV faylga ham saqlash
    results['morphological'].to_csv('morphological_analysis.csv', index=False, encoding='utf-8-sig')
    results['syntactic'].to_csv('syntactic_analysis.csv', index=False, encoding='utf-8-sig')

    print("CSV fayllar ham saqlandi: morphological_analysis.csv, syntactic_analysis.csv")


if __name__ == "__main__":
    main()
