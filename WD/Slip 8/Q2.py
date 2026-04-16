# Slip 8
# Q. 2) Download the groceries dataset. Write a python program to read the dataset and display its
# information. Preprocess the data (drop null values etc.) Convert the categorical values into numeric
# format. Apply the apriori algorithm on the above dataset to generate the frequent itemsets and association
# rules. [Marks 15]

# Import libraries
import pandas as pd
from mlxtend.preprocessing import TransactionEncoder
from mlxtend.frequent_patterns import apriori, association_rules

# 1. Read dataset
df = pd.read_csv("groceries.csv", header=None)
print("Dataset:\n", df.head())
print("\nInformation:")
print(df.info())

# 2. Drop null values
df = df.dropna(how='all')

# 3. Create transactions
transactions = []
for i in range(len(df)):
    row = df.iloc[i].dropna().tolist()
    transactions.append(row)

# 4. Convert categorical values into numeric format
te = TransactionEncoder()
te_data = te.fit(transactions).transform(transactions)
new_df = pd.DataFrame(te_data, columns=te.columns_)

print("\nConverted Dataset:\n", new_df.head())

# 5. Apply apriori algorithm
frequent_itemsets = apriori(new_df, min_support=0.02, use_colnames=True)
print("\nFrequent Itemsets:\n", frequent_itemsets)

# 6. Generate association rules
rules = association_rules(frequent_itemsets, metric="confidence", min_threshold=0.3)
print("\nAssociation Rules:\n", rules)
