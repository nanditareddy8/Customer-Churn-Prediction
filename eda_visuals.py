import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# 1. Load the CLEAN data (created by your data_cleaning.py script)
df = pd.read_csv("clean_churn_data.csv")

# 2. Set chart style
sns.set_theme(style="whitegrid")

# 3. Chart 1: Contract Type
plt.figure(figsize=(8, 5))
sns.countplot(data=df, x='Contract', hue='Churn', palette='Set2')
plt.title('Customer Churn by Contract Type', fontsize=14, fontweight='bold')
plt.tight_layout()
plt.show()

# 4. Chart 2: Monthly Charges
plt.figure(figsize=(8, 5))
sns.boxplot(data=df, x='Churn', y='MonthlyCharges', palette='Set2')
plt.title('Monthly Charges vs. Churn', fontsize=14, fontweight='bold')
plt.tight_layout()
plt.show()