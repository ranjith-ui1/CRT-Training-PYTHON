'''
Create class Product.
Store:
product_id
product_name
reviews
Positive words:
'''
class Product:
    def __init__(self, product_id, product_name, reviews):
        self.product_id = product_id
        self.product_name = product_name
        self.reviews = list(set(reviews))

    def positive_count(self):
        positive_words = {"good", "excellent", "amazing", "super", "fast"}

        count = 0

        for review in self.reviews:
            words = review.lower().split()

            for word in words:
                if word in positive_words:
                    count += 1

        return count


n = int(input())

products = []
word_freq = {}

for _ in range(n):
    pid = input()
    pname = input()

    r = int(input())

    reviews = []

    for _ in range(r):
        review = input()
        reviews.append(review)

        for word in review.lower().split():
            word_freq[word] = word_freq.get(word, 0) + 1

    products.append(Product(pid, pname, reviews))

most_repeated = max(word_freq, key=word_freq.get)

best_product = max(products, key=lambda p: p.positive_count())

for p in products:
    print(p.product_name, "Positive Reviews:", p.positive_count())

print("Most Repeated Word:", most_repeated)
print("Best Product:", best_product.product_name)