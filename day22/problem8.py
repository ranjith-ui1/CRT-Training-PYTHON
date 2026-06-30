'''
Create class Post.
Extract hashtags.
Count frequencies using dictionary.
Trending hashtag:
Find user with maximum hashtags.
'''
class Post:
    def __init__(self, username, caption):
        self.username = username
        self.caption = caption

    def hashtags(self):
        return [word for word in self.caption.split()
                if word.startswith("#")]


n = int(input())

posts = []

freq = {}

max_user = ""
max_count = 0

for _ in range(n):
    username = input()
    caption = input()

    post = Post(username, caption)
    posts.append(post)

    tags = post.hashtags()

    if len(tags) > max_count:
        max_count = len(tags)
        max_user = username

    for tag in tags:
        freq[tag] = freq.get(tag, 0) + 1

trending = max(freq, key=freq.get)

print("Trending Hashtag:", trending)

print("Frequency Table:")
for tag, count in freq.items():
    print(tag, count)

print("Most Active Hashtag User:", max_user)