# HomeEx10GroceryDataSet.py

This program performs a specialized market basket analysis on the `grocery_dataset.txt` dataset. Its purpose is to find association rules with a specific structure: 3 antecedent items leading to 2 consequent items (a 3 -> 2 rule).

The script was run with several `min_support` thresholds to find these rules. The following `min_support` values were tested:

*   0.047
*   0.03
*   0.01
*   0.005

**Outcome:** No association rules with a 3 -> 2 structure were found, even with a very low `min_support` of 0.005. This suggests that there are no strong purchasing patterns of this type in the dataset with a meaningful level of support.