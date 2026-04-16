# Slip 16
# Q. 2) Consider any text paragraph. Preprocess the text to remove any special characters and digits.
# Generate the summary using extractive summarization process [Marks 15]

# Import libraries
import re
from collections import Counter

# 1. Input text paragraph
text = """Python is a popular programming language. It is simple and easy to learn.
Python is used in web development, data science, machine learning and automation.
Many students learn Python because it is powerful and useful in real world applications."""

print("Original Text:\n", text)

# 2. Preprocess the text
clean_text = re.sub(r'[^A-Za-z. ]', '', text)
print("\nClean Text:\n", clean_text)

# 3. Split into sentences
sentences = clean_text.split('.')
sentences = [s.strip() for s in sentences if s.strip()!=""]

# 4. Word frequency
words = clean_text.lower().split()
freq = Counter(words)

# 5. Sentence scoring
sentence_score = {}
for sentence in sentences:
    score = 0
    for word in sentence.lower().split():
        score += freq[word]
    sentence_score[sentence] = score

# 6. Generate extractive summary
summary_sentences = sorted(sentence_score, key=sentence_score.get, reverse=True)[:2]
summary = ". ".join(summary_sentences)

print("\nSummary:\n", summary)
