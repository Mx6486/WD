# Slip 6
# Q. 2) Create the following dataset in python & Convert the categorical values into numeric format.
# Apply the apriori algorithm on the above dataset to generate the frequent itemsets and association rules.
# Repeat the process with different min_sup values. [Marks 15]

#pip install mlxtend

# Import libraries
import pandas as pd
from mlxtend.preprocessing import TransactionEncoder
from mlxtend.frequent_patterns import apriori, association_rules

# 1. Create dataset
dataset = [
    ['Bread', 'Milk'],
    ['Bread', 'Diaper', 'Beer', 'Eggs'],
    ['Milk', 'Diaper', 'Beer', 'Coke'],
    ['Bread', 'Milk', 'Diaper', 'Beer'],
    ['Bread', 'Milk', 'Diaper', 'Coke']
]

# 2. Convert categorical data into numeric format
te = TransactionEncoder()
te_data = te.fit(dataset).transform(dataset)
df = pd.DataFrame(te_data, columns=te.columns_)

print("Dataset:\n", df)

# 3. Apply apriori (min_sup = 0.6)
frequent_itemsets = apriori(df, min_support=0.6, use_colnames=True)
print("\nFrequent Itemsets (min_sup=0.6):\n", frequent_itemsets)

# 4. Generate association rules
rules = association_rules(frequent_itemsets, metric="confidence", min_threshold=0.7)
print("\nAssociation Rules:\n", rules)

# 5. Repeat with different min_sup (0.4)
frequent_itemsets2 = apriori(df, min_support=0.4, use_colnames=True)
print("\nFrequent Itemsets (min_sup=0.4):\n", frequent_itemsets2)

rules2 = association_rules(frequent_itemsets2, metric="confidence", min_threshold=0.7)
print("\nAssociation Rules:\n", rules2)
