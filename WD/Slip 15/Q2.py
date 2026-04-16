# Slip 15
# Q. 2) Create the following dataset in python & Convert the categorical values into numeric format.Apply
# the apriori algorithm on the above dataset to generate the frequent itemsets and association rules. Repeat
# the process with different min_sup values. [Marks 15]

#pip install mlxtend
# Import libraries
import pandas as pd
from mlxtend.preprocessing import TransactionEncoder
from mlxtend.frequent_patterns import apriori, association_rules

# 1. Create dataset
dataset = [
    ['Tata', 'Nexon', '2017'],
    ['MG', 'Astor', '2021'],
    ['KIA', 'Seltos', '2019'],
    ['Hyundai', 'Creta', '2015']
]

# 2. Convert categorical values into numeric format
te = TransactionEncoder()
te_data = te.fit(dataset).transform(dataset)
df = pd.DataFrame(te_data, columns=te.columns_)

print("Dataset:\n", df)

# 3. Apply apriori (min_sup = 0.5)
frequent_itemsets = apriori(df, min_support=0.5, use_colnames=True)
print("\nFrequent Itemsets (0.5):\n", frequent_itemsets)

# 4. Generate association rules
if not frequent_itemsets.empty:
    rules = association_rules(frequent_itemsets, metric="confidence", min_threshold=0.7)
    print("\nAssociation Rules:\n", rules)
else:
    print("\nNo frequent itemsets found")

# 5. Repeat with different min_sup (0.25)
frequent_itemsets2 = apriori(df, min_support=0.25, use_colnames=True)
print("\nFrequent Itemsets (0.25):\n", frequent_itemsets2)

if not frequent_itemsets2.empty:
    rules2 = association_rules(frequent_itemsets2, metric="confidence", min_threshold=0.7)
    print("\nAssociation Rules:\n", rules2)
else:
    print("\nNo association rules found")
