import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report

# 1. Load the clean data
df = pd.read_csv("clean_churn_data.csv")

# 2. A better way to encode text to numbers
# We apply LabelEncoder to EVERY column that contains text.
le = LabelEncoder()
for column in df.columns:
    if df[column].dtype == 'object' or df[column].dtype == 'str':
        df[column] = le.fit_transform(df[column].astype(str))

# 3. Separate the data into Features (X) and Target (y)
X = df.drop('Churn', axis=1) 
y = df['Churn']              

# 4. Split into Training (80%) and Testing (20%) sets
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# 5. Build the Model (Random Forest)
model = RandomForestClassifier(random_state=42)
model.fit(X_train, y_train)

# 6. Make predictions
y_pred = model.predict(X_test)

# 7. Evaluate
print("--- Model Evaluation ---")
print(f"Accuracy: {accuracy_score(y_test, y_pred):.2f}")
print("\n--- Classification Report ---")
print(classification_report(y_test, y_pred))

# 8. Find the most important features
importances = model.feature_importances_
feature_names = X.columns
feature_importance_df = pd.DataFrame({'Feature': feature_names, 'Importance': importances})
feature_importance_df = feature_importance_df.sort_values(by='Importance', ascending=False)

print("\n--- Top 5 Factors Influencing Churn ---")
print(feature_importance_df.head(5))