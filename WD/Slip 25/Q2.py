# Slip 25
# Q. 2) Consider the following dataset :
# https://www.kaggle.com/datasets/seungguini/youtube-comments-for-covid19-relatedvideos?select=covid_2021_1.csv
# Write a Python script for the following :
# i. Read the dataset and perform data cleaning operations on it.
# ii. Tokenize the comments in words.
# iii. Perform sentiment analysis and find the percentage of positive, negative and neutral comments. [Marks 15]

#pip install nltk
# Import libraries
import pandas as pd
from textblob import TextBlob
from nltk.tokenize import word_tokenize

# 1. Read dataset
df = pd.read_csv("covid_2021_1.csv")
print("Dataset:\n", df.head())

# 2. Data cleaning
df = df.dropna()
df = df.drop_duplicates()

print("\nInformation:")
print(df.info())

# 3. Tokenize comments in words
df["tokens"] = df["Comment"].astype(str).apply(word_tokenize)
print("\nTokenized Comments:\n", df["tokens"].head())

# 4. Perform sentiment analysis
def get_sentiment(text):
    polarity = TextBlob(str(text)).sentiment.polarity
    if polarity > 0:
        return "Positive"
    elif polarity < 0:
        return "Negative"
    else:
        return "Neutral"

df["Sentiment"] = df["Comment"].apply(get_sentiment)

# 5. Find percentage of sentiments
sentiment_percent = df["Sentiment"].value_counts(normalize=True) * 100

print("\nSentiment Percentage:\n", sentiment_percent)
