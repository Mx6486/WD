# Slip 20
# Q. 2) Consider text paragraph."""Hello all, Welcome to Python Programming Academy. Python
# Programming Academy is a nice platform to learn new programming skills. It is difficult to get enrolled
# in this Academy."""Remove the stopwords. [Marks 15]

#pip install nltk
# Import libraries
import nltk
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize

# 1. Input text
text = """Hello all, Welcome to Python Programming Academy. Python Programming Academy is a nice platform to learn new programming skills. It is difficult to get enrolled in this Academy."""

print("Original Text:\n", text)

# 2. Tokenize words
words = word_tokenize(text)

# 3. Remove stopwords
stop_words = set(stopwords.words("english"))
filtered_words = [word for word in words if word.lower() not in stop_words]

print("\nWords after removing stopwords:\n", filtered_words)
