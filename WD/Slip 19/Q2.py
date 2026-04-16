# Slip 19
# Q. 2) Download the movie_review.csv dataset from Kaggle by using the following link
# :https://www.kaggle.com/nltkdata/movie-review/version/3?select=movie_review.csv to perform
# sentiment analysis on above dataset and create a wordcloud. [Marks 15]

# Import libraries
import pandas as pd
import matplotlib.pyplot as plt
from textblob import TextBlob
from wordcloud import WordCloud

# 1. Read dataset
df = pd.read_csv("movie_review.csv")
print("Dataset:\n", df.head())
print("\nInformation:")
print(df.info())

# 2. Drop null values
df = df.dropna()

# 3. Sentiment analysis
def get_sentiment(text):
    polarity = TextBlob(str(text)).sentiment.polarity
    if polarity > 0:
        return "Positive"
    elif polarity < 0:
        return "Negative"
    else:
        return "Neutral"

df["Sentiment"] = df["text"].apply(get_sentiment)

print("\nSentiment Count:\n", df["Sentiment"].value_counts())

# 4. Create wordcloud
text = " ".join(df["text"].astype(str))

wc = WordCloud(width=800, height=400, background_color="white").generate(text)
plt.imshow(wc)
plt.axis("off")
plt.show()
