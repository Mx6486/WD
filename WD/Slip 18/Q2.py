# Slip 18
# Q. 2) Consider any text paragraph. Remove the stopwords. Tokenize the paragraph to extract words and
# sentences. Calculate the word frequency distribution and plot the frequencies. Plot the wordcloud of the
# text. [Marks 15]

# Import libraries
import nltk
import matplotlib.pyplot as plt
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize, sent_tokenize
from nltk.probability import FreqDist
from wordcloud import WordCloud

# 1. Input text paragraph
text = """Python is a popular programming language. It is easy to learn and easy to use.
Python is used in web development, machine learning, data science and automation."""

# 2. Tokenize sentences and words
sentences = sent_tokenize(text)
words = word_tokenize(text)

print("Sentences:\n", sentences)
print("\nWords:\n", words)

# 3. Remove stopwords
stop_words = set(stopwords.words("english"))
filtered_words = [word for word in words if word.lower() not in stop_words and word.isalpha()]

print("\nWords after removing stopwords:\n", filtered_words)

# 4. Calculate frequency distribution
fdist = FreqDist(filtered_words)
print("\nWord Frequency:\n", fdist)

# 5. Plot word frequencies
fdist.plot()

# 6. Plot wordcloud
wc = WordCloud(width=800, height=400, background_color='white').generate(" ".join(filtered_words))
plt.imshow(wc)
plt.axis("off")
plt.show()
