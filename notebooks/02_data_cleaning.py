
import pandas as pd

# STEP 1: Load original dataset
df = pd.read_csv("data/Nassau Candy Distributor.csv")

print("ORIGINAL DATA:", df.shape)

# STEP 2: Create a separate copy
clean_df = df.copy()

# STEP 3: Remove unwanted spaces from column names
clean_df.columns = clean_df.columns.str.strip()

# STEP 4: Remove unwanted spaces from text values
text_columns = clean_df.select_dtypes(include="object").columns

for column in text_columns:
    clean_df[column] = clean_df[column].str.strip()

# STEP 5: Check missing values
print("\nMISSING VALUES:")
print(clean_df.isnull().sum())

# STEP 6: Check duplicate records
print("\nDUPLICATE ROWS:")
print(clean_df.duplicated().sum())

# STEP 7: Check invalid financial values
print("\nINVALID SALES:", (clean_df["Sales"] <= 0).sum())
print("INVALID COST:", (clean_df["Cost"] < 0).sum())
print("INVALID PROFIT:", (clean_df["Gross Profit"] < 0).sum())
print("INVALID UNITS:", (clean_df["Units"] <= 0).sum())

# STEP 8: Validate profit calculation
clean_df["Profit Difference"] = (
    clean_df["Sales"] - clean_df["Cost"]
    - clean_df["Gross Profit"]
)

print("\nPROFIT MISMATCHES:")
print((clean_df["Profit Difference"].abs() > 0.01).sum())

# STEP 9: Convert dates into proper date format
clean_df["Order Date"] = pd.to_datetime(
    clean_df["Order Date"],
    format="%d-%m-%Y",
    errors="coerce"
)

clean_df["Ship Date"] = pd.to_datetime(
    clean_df["Ship Date"],
    format="%d-%m-%Y",
    errors="coerce"
)

print("\nINVALID ORDER DATES:",
      clean_df["Order Date"].isna().sum())

print("INVALID SHIP DATES:",
      clean_df["Ship Date"].isna().sum())

# STEP 10: Calculate shipping duration
clean_df["Shipping Days"] = (
    clean_df["Ship Date"] - clean_df["Order Date"]
).dt.days

print("\nSHIPPING DURATION:")
print(clean_df["Shipping Days"].describe())

print("\nSHIPMENT BEFORE ORDER:",
      (clean_df["Shipping Days"] < 0).sum())

# STEP 11: Calculate Gross Margin
clean_df["Gross Margin (%)"] = (
    clean_df["Gross Profit"] / clean_df["Sales"]
) * 100

# STEP 12: Save cleaned dataset
clean_df.to_csv(
    "data/cleaned_nassau_candy.csv",
    index=False
)

print("\nCLEANING COMPLETED!")
print("Cleaned dataset saved successfully.")
print("FINAL DATA SIZE:", clean_df.shape)
