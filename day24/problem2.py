class WordAnalyzer:
    def _init_(self):
        self.words = []

    def load_words(self):
        try:
            with open("words.txt", "r") as file:
                for line in file:
                    word = line.strip()
                    if word:  # Ignore empty lines
                        self.words.append(word)
        except FileNotFoundError:
            print("File Not Found")
            return False
        return True

    def get_frequency(self, word):
        return self.words.count(word)


analyzer = WordAnalyzer()

if analyzer.load_words():
    try:
        query = input().strip()

        if not isinstance(query, str):
            print("Invalid Query")
        else:
            print(analyzer.get_frequency(query))

    except Exception:
        print("Invalid Query")