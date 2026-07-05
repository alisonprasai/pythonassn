class TextAnalyzer:
    def __init__(self, text):
        self.text = text

    def word_count(self):
        return len(self.text.split())


analyzer = TextAnalyzer("python is a fun and powerful programming language")
print(analyzer.word_count())