class EmptySentenceError(Exception):
    pass


class InvalidSentenceError(Exception):
    pass


class SentenceTooLongError(Exception):
    pass


class SentenceAnalyzer:
    def analyze(self, sentence):
        if sentence.strip() == "":
            raise EmptySentenceError("Sentence cannot be empty.")

        if sentence.strip().isdigit():
            raise InvalidSentenceError(
                "Sentence cannot contain only digits."
            )

        if len(sentence) > 100:
            raise SentenceTooLongError(
                "Sentence length exceeds 100 characters."
            )

        vowels = sum(1 for ch in sentence if ch.lower() in "aeiou")
        words = len(sentence.split())
        uppercase = sum(1 for ch in sentence if ch.isupper())

        print(f"Vowels: {vowels}")
        print(f"Words: {words}")
        print(f"Uppercase Letters: {uppercase}")


# Input
sentence = input()

analyzer = SentenceAnalyzer()

try:
    analyzer.analyze(sentence)
except EmptySentenceError as e:
    print(f"EmptySentenceError: {e}")
except InvalidSentenceError as e:
    print(f"InvalidSentenceError: {e}")
except SentenceTooLongError as e:
    print(f"SentenceTooLongError: {e}")