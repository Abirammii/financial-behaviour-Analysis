# src/data_cleaning.py
import pandas as pd
import os

# Load raw data
raw_path = "data_raw/BankChurners.csv"   # rename if your file name differs
df = pd.read_csv(raw_path)

print("🔹 Raw shape:", df.shape)

# Drop unnecessary columns
drop_cols = [
    "Attrition_Flag",
    "Naive_Bayes_Classifier_Attrition_Flag_Card_Category_Contacts_Count_12_mon_Dependent_count_Education_Level_Months_Inactive_12_mon_1",
    "Naive_Bayes_Classifier_Attrition_Flag_Card_Category_Contacts_Count_12_mon_Dependent_count_Education_Level_Months_Inactive_12_mon_2"
]
df = df.drop(columns=drop_cols, errors="ignore")

# Rename columns (optional for easier access)
df.rename(columns={
    "CLIENTNUM": "Customer_ID",
    "Customer_Age": "Age",
    "Dependent_count": "Dependents",
    "Education_Level": "Education",
    "Marital_Status": "MaritalStatus",
    "Income_Category": "Income",
    "Card_Category": "CardType",
    "Months_on_book": "Tenure",
    "Total_Relationship_Count": "RelationshipCount",
    "Months_Inactive_12_mon": "InactiveMonths",
    "Contacts_Count_12_mon": "ContactsLast12M",
    "Total_Trans_Amt": "TotalTransactionAmount",
    "Total_Trans_Ct": "TotalTransactionCount",
    "Total_Ct_Chng_Q4_Q1": "TransactionChangeRatio",
    "Avg_Utilization_Ratio": "AvgUtilization"
}, inplace=True)

# Handle missing values
df = df.dropna()

# Optional: remove duplicates
df = df.drop_duplicates()

# Ensure numeric columns are correct
numeric_cols = [
    "Age", "Dependents", "Tenure", "RelationshipCount", "InactiveMonths",
    "ContactsLast12M", "Credit_Limit", "Total_Revolving_Bal",
    "TotalTransactionAmount", "TotalTransactionCount",
    "TransactionChangeRatio", "AvgUtilization"
]
for col in numeric_cols:
    df[col] = pd.to_numeric(df[col], errors="coerce")

# Save processed data
os.makedirs("data_processed", exist_ok=True)
processed_path = "data_processed/cleaned_customers.csv"
df.to_csv(processed_path, index=False)

print("✅ Cleaned dataset saved at:", processed_path)
print("🧩 Final shape:", df.shape)
print(df.head())
