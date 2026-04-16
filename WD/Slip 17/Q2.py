# Slip 17
# Q. 2) Consider text paragraph.So, keep working. Keep striving. Never give up. Fall down seven times, get
# up eight. Ease is a greater threat to progress than hardship. Ease is a greater threat to progress than
# hardship. So, keep moving, keep growing, keep learning. See you at work.Preprocess the text to remove
# any special characters and digits. Generate the summary using extractive summarization process. [Marks 15]

# Import libraries
import re
from collections import Counter

# 1. Input text
text = """So, keep working. Keep striving. Never give up. Fall down seven times, get up eight.
Ease is a greater threat to progress than hardship. Ease is a greater threat to progress than hardship.
So, keep moving, keep growing, keep learning. See you at work."""

print("Original Text:\n", text)

# 2. Preprocess text
clean_text = re.sub(r'[^A-Za-z. ]', '', text)
print("\nClean Text:\n", clean_text)

# 3. Split into sentences
sentences = clean_text.split('.')
sentences = [s.strip() for s in sentences if s.strip()!=""]

# 4. Word frequency
words = clean_text.lower().split()
freq = Counter(words)

# 5. Sentence scoring
score = {}
for sentence in sentences:
    s = 0
    for word in sentence.lower().split():
        s += freq[word]
    score[sentence] = s

# 6. Generate summary
summary_sentences = sorted(score, key=score.get, reverse=True)[:2]
summary = ". ".join(summary_sentences)

print("\nSummary:\n", summary)
