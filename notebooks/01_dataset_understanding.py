
# ==================================
# NASSAU CANDY DATA ANALYSIS
# LESSON 1: DATASET UNDERSTANDING
# ==================================

import pandas as pd

# Step 1: Read CSV dataset
df = pd.read_csv("data/Nassau Candy Distributor.csv")

# Step 2: Display first five records
print("\n--- FIRST FIVE RECORDS ---")
print(df.head())

# Step 3: Display dataset size
print("\n--- DATASET SIZE ---")
print(df.shape)

# Step 4: Display column names
print("\n--- COLUMN NAMES ---")
print(df.columns.tolist())

# Step 5: Display information
print("\n--- DATASET INFORMATION ---")
df.info()

# Step 6: Check missing values
print("\n--- MISSING VALUES ---")
print(df.isnull().sum())

# Step 7: Check duplicate records
print("\n--- DUPLICATE RECORDS ---")
print(df.duplicated().sum())
