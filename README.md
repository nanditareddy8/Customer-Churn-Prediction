# Customer Churn Prediction & Analysis

## 📌 Project Overview
Built a machine learning pipeline to predict customer churn for a telecommunications company. The goal was to identify key factors driving customer attrition and build a predictive model to help the business implement targeted retention strategies.

## 🛠️ Technologies Used
* **Python** (Pandas, NumPy) - Data manipulation and EDA
* **Matplotlib / Seaborn** - Data visualization
* **Scikit-Learn** - Machine Learning (Random Forest Classifier)

## ⚙️ Project Pipeline
1. **Data Cleaning:** Handled missing values in `TotalCharges` and dropped non-predictive columns (e.g., `customerID`).
2. **Exploratory Data Analysis (EDA):** Visualized churn rates by contract type and monthly charges to identify initial trends.
3. **Machine Learning:** Encoded categorical variables, split the data into training/testing sets (80/20), and trained a Random Forest Classifier.

## 📈 Results & Insights
*   **Model Performance:** Achieved an overall accuracy of **79%**.
*   **Top Churn Drivers:** The most influential features predicting churn were `TotalCharges`, `MonthlyCharges`, `Tenure`, and `Contract Type`.
*   **Business Recommendation:** Customers on month-to-month contracts with high monthly bills and short tenure are the highest risk. The company should target this segment with loyalty discounts or incentives to upgrade to 1-year contracts.

## 📊 Visualizations
### Churn by Contract Type
![Churn by Contract](Figure_1.png)

### Monthly Charges vs Churn
![Churn by Charges](Figure_2.png)

### Model Results & Top Factors
![Model Results](model_result.png)
