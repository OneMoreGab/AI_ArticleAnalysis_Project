""" Analyze the frequency of words in an article. """
import os
import pandas as pd
import nltk
import re
from collections import defaultdict
from nltk.stem import WordNetLemmatizer
from nltk.corpus import wordnet
from nltk import pos_tag
from nltk.tokenize import word_tokenize
from datetime import datetime
from os.path import splitext
import matplotlib.pyplot as plt
from wordcloud import WordCloud
from my_logger import logger


class ArticleAnalyzer:
    """Analyze the frequency of words in an article."""

    def __init__(self, article_path, words_3000_path, words_truncate_path):
        self.article_path = article_path
        self.words_3000_path = words_3000_path
        self.words_truncate_path = words_truncate_path
        self.lemmatizer = WordNetLemmatizer()
        self.wordcloud_filename = None
        self.excel_filename = None

        # Download the resources needed for nltk
        nltk.download('averaged_perceptron_tagger')
        nltk.download('wordnet')
        nltk.download('punkt')
        nltk.download('stopwords')
        nltk.download('omw')
        nltk.download('sentiwordnet')
        nltk.download('vader_lexicon')
        nltk.download('maxent_ne_chunker')
        nltk.download('words')
        nltk.download('treebank')

    @staticmethod
    def get_wordnet_pos(treebank_tag):
        """Converts treebank tags to wordnet tags."""
        if treebank_tag.startswith('J'):
            return wordnet.ADJ
        elif treebank_tag.startswith('V'):
            return wordnet.VERB
        elif treebank_tag.startswith('N'):
            return wordnet.NOUN
        elif treebank_tag.startswith('R'):
            return wordnet.ADV
        else:
            return ''

    def analyze(self):
        """Analyze the frequency of words in the article."""
        # Reading files
        with open(self.article_path, 'r', encoding='utf-8') as f:
            article = f.read().lower()

        with open(self.words_3000_path, 'r', encoding='utf-8') as f:
            words_3000 = set(line.strip().lower() for line in f)

        with open(self.words_truncate_path, 'r', encoding='utf-8') as f:
            words_truncate = set(line.strip().lower() for line in f)

        # Tokenization and POS tagging
        words = word_tokenize(article)
        tagged = pos_tag(words)

        # Frequency analysis
        frequency = defaultdict(int)
        word_forms = defaultdict(set)
        in_3000_words = defaultdict(lambda: '否')
        for word, tag in tagged:
            if not re.match('^[a-zA-Z]+$', word):
                continue
            wordnet_pos = self.get_wordnet_pos(tag)
            lemma = self.lemmatizer.lemmatize(word, pos=wordnet_pos) if wordnet_pos else self.lemmatizer.lemmatize(word)
            if lemma in words_truncate:
                continue
            in_3000_words[lemma] = 'Yes' if lemma in words_3000 else 'No'
            frequency[lemma] += 1
            word_forms[lemma].add(word)

        # DataFrame creation
        data = {
            'Word': list(frequency.keys()),
            'frequency of occurrence': list(frequency.values()),
            'word form': [', '.join(forms) for forms in word_forms.values()],
            'Whether it exists in the corpus': list(in_3000_words.values())
        }
        df = pd.DataFrame(data)

        # Saving results
        now = datetime.now()
        filename_base = f"word_frequency_{splitext(os.path.basename(self.article_path))[0]}_{now.strftime('%Y_%m_%d_%H_%M')}"
        output_dir = os.path.join(os.path.dirname(self.article_path), "result")

        # Create the directory if it does not exist
        os.makedirs(output_dir, exist_ok=True)
        self.excel_filename = os.path.join(output_dir, f"{filename_base}.xlsx")

        try:
            df.to_excel(self.excel_filename, index=False, engine='openpyxl')
        except OSError as e:
            logger.log(f"Error saving file: {e}")
            return

        df.to_excel(self.excel_filename, index=False, engine='openpyxl')
        # WordCloud generation
        filtered_frequency = {word: freq for word, freq in frequency.items() if word in words_3000}
        wordcloud = WordCloud(width=800, height=400, background_color="white").generate_from_frequencies(
            filtered_frequency)
        plt.figure(figsize=(10, 5))
        plt.imshow(wordcloud, interpolation="bilinear")
        plt.show()
        self.wordcloud_filename = os.path.join(output_dir, f"{filename_base}.png")
        wordcloud.to_file(self.wordcloud_filename)

    def get_image_path(self):
        """Get the path of the word cloud image."""
        return self.wordcloud_filename

    def get_report_path(self):
        """Get the path of the Excel report."""
        return self.excel_filename


if __name__ == "__main__":
    article_path = 'tests/demo_article.txt'
    words_3000_path = 'tests/demo_words_3000.txt'
    words_truncate_path = 'tests/demo_words_ignore.txt'
    analyzer = ArticleAnalyzer(article_path, words_3000_path, words_truncate_path)
    analyzer.analyze()
    print(f"Word cloud image saved to: {analyzer.get_image_path()}")
    print(f"Excel report saved to: {analyzer.get_report_path()}")
