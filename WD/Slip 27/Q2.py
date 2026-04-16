# Slip 27
# Q. 2 ) Create your own transactions dataset and apply the above process on your dataset [Marks 15]

# pip install mlxtend
# Import libraries
import pandas as pd
from mlxtend.preprocessing import TransactionEncoder
from mlxtend.frequent_patterns import apriori, association_rules

# 1. Create transactions dataset
dataset = [
    ['Rice', 'Sugar', 'Tea'],
    ['Tea', 'Biscuits'],
    ['Rice', 'Tea', 'Sugar'],
    ['Sugar', 'Biscuits'],
    ['Rice', 'Biscuits', 'Tea']
]

# 2. Convert categorical values into numeric format
te = TransactionEncoder()
te_data = te.fit(dataset).transform(dataset)
df = pd.DataFrame(te_data, columns=te.columns_)

print("Dataset:\n", df)

# 3. Apply apriori algorithm
frequent_itemsets = apriori(df, min_support=0.4, use_colnames=True)
print("\nFrequent Itemsets:\n", frequent_itemsets)

# 4. Generate association rules
rules = association_rules(frequent_itemsets, metric="confidence", min_threshold=0.5)
print("\nAssociation Rules:\n", rules)
