import pandas as pd

# 1. Load the raw data
file_name = "WA_Fn-UseC_-Telco-Customer-Churn.csv"
df = pd.read_csv(file_name)

# 2. Clean the TotalCharges column
df['TotalCharges'] = pd.to_numeric(df['TotalCharges'], errors='coerce')
df['TotalCharges'] = df['TotalCharges'].fillna(0)

# 3. Drop the customerID column
df = df.drop('customerID', axis=1)

# 4. Save the clean data to a new file!
df.to_csv("clean_churn_data.csv", index=False)
print("✅ Clean data saved as clean_churn_data.csv")