# Slip 23
# Q. 2) Consider any text paragraph. Preprocess the text to remove any special characters and digits. [Marks 15]

# Import library
import re

# 1. Input text
text = """Python Programming 101! It is easy to learn, and used in 2023 for many applications."""

print("Original Text:\n", text)

# 2. Remove special characters and digits
clean_text = re.sub(r'[^A-Za-z ]', '', text)

print("\nClean Text:\n", clean_text)
