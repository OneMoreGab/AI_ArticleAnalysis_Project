""" AI analysis class. """
import time
from PySide6.QtCore import QThread, Signal
from transformers import pipeline, GenerationConfig, GPT2Tokenizer
from nltk.tokenize import sent_tokenize

class AIAnalysis:
    """ AI analysis class. """
    def __init__(self):
        """ Initialize the AI analysis class."""
        self.tokenizer = GPT2Tokenizer.from_pretrained("gpt2")
        self.config = GenerationConfig(max_new_tokens=300, temperature=0.5, num_return_sequences=1)
        self.generator = pipeline('text-generation', model='gpt2', generation_config=self.config)

    def analyze(self, prompt):
        """ Analyze the article. """
        description = self.generator(prompt,
                                      do_sample=True,
                                      temperature=0.7,
                                      max_new_tokens=500,
                                      no_repeat_ngram_size=2,
                                      pad_token_id=self.tokenizer.eos_token_id)[0]['generated_text'].strip()
        return description

    def summary_article(self, article_path):
        """ Summarize an article. """
        # Read the article
        with open(article_path, 'r', encoding='utf-8') as f:
            article = f.read()

        # Tokenize the article into sentences
        sentences = sent_tokenize(article)

        # Use the first 5 sentences as a prompt for the analyze method
        prompt = ''.join(sentences[:5])

        # Generate a summary of the article
        summary = self.analyze(prompt)

        return summary

class AnalysisThread(QThread):
    """ Thread for AI analysis."""
    analysis_done = Signal(str)

    def __init__(self, ai_analysis, article_path):
        """ Initialize the thread."""
        QThread.__init__(self)
        self.ai_analysis = ai_analysis
        self.article_path = article_path

    def run(self):
        """ Run the thread."""
        analysis_result = self.ai_analysis.summary_article(self.article_path)
        self.analysis_done.emit(analysis_result)

if __name__ == '__main__':
    ai_analysis = AIAnalysis()
    prompt = "The article is about"
    analysis_result = ai_analysis.summary_article("demo_article.txt")
    print(analysis_result)