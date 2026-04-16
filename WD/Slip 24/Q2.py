# Slip 24
# Q. 2) Consider the following dataset : https://www.kaggle.com/datasets/datasnaek/youtubenew?select=INvideos.csv
# Write a Python script for the following :
# i. Read the dataset and perform data cleaning operations on it.
# ii. Find the total views, total likes, total dislikes and comment count. [Marks 15]

# Import libraries
import pandas as pd

# 1. Read dataset
df = pd.read_csv("INvideos.csv")
print("Dataset:\n", df.head())

# 2. Data cleaning
df = df.dropna()
df = df.drop_duplicates()

print("\nInformation:")
print(df.info())

# 3. Find totals
total_views = df["views"].sum()
total_likes = df["likes"].sum()
total_dislikes = df["dislikes"].sum()
total_comments = df["comment_count"].sum()

print("\nTotal Views =", total_views)
print("Total Likes =", total_likes)
print("Total Dislikes =", total_dislikes)
print("Total Comment Count =", total_comments)
