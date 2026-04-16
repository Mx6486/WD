# Slip 22
# Q. 2) Consider any text paragraph. Remove the stopwords. [Marks 15]

# Import libraries
import nltk
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize

# 1. Input text
text = """Python is a powerful programming language. It is easy to learn and widely used in many applications."""

print("Original Text:\n", text)

# 2. Tokenize words
words = word_tokenize(text)

# 3. Remove stopwords
stop_words = set(stopwords.words("english"))
filtered_words = [word for word in words if word.lower() not in stop_words]

print("\nWords after removing stopwords:\n", filtered_words)
