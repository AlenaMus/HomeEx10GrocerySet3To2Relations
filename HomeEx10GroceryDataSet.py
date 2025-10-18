from mlxtend.frequent_patterns import apriori, association_rules
import csv
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

#get_ipython().magic('matplotlib inline')

grocery_items = set()
with open("grocery_dataset.txt") as f:
    reader = csv.reader(f, delimiter=",")
    for i, line in enumerate(reader):
        grocery_items.update(line)

output_list = list()
with open("grocery_dataset.txt") as f:
    reader = csv.reader(f, delimiter=",")
    for i, line in enumerate(reader):
        row_val = {item:0 for item in grocery_items}
        row_val.update({item:1 for item in line})
        output_list.append(row_val)
grocery = pd.DataFrame(output_list)

grocery.head()



#Generatig frequent itemsets
frequent_itemsets = apriori(grocery, min_support=0.005, use_colnames=True)

#generating rules
my_rules = association_rules(frequent_itemsets, metric="lift", min_threshold=1)

# Filter for rules with 3 antecedents and 2 consequents
my_rules['antecedent_len'] = my_rules['antecedents'].apply(lambda x: len(x))
my_rules['consequent_len'] = my_rules['consequents'].apply(lambda x: len(x))

filtered_rules = my_rules[(my_rules['antecedent_len'] == 3) & (my_rules['consequent_len'] == 2)].copy()

# Format and save the filtered rules
if not filtered_rules.empty:
    filtered_rules.loc[:, 'antecedents'] = filtered_rules['antecedents'].apply(lambda x: ', '.join(list(x)))
    filtered_rules.loc[:, 'consequents'] = filtered_rules['consequents'].apply(lambda x: ', '.join(list(x)))
    filtered_rules.loc[:, 'rule'] = filtered_rules['antecedents'] + ' -> ' + filtered_rules['consequents']
    rules_to_save = filtered_rules[['rule', 'support', 'confidence', 'lift']]
    rules_to_save.to_csv('rules_3_to_2.txt', sep='\t', index=False)
    print("Found and saved rules with 3 antecedents and 2 consequents to rules_3_to_2.txt")
else:
    print("No rules found with 3 antecedents and 2 consequents.")

