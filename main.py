
import pandas as pd

# Load the dataset
df = pd.read_csv("retail-sales-raw.csv")

# Display first five records
print(df.head())

# Display last five records
print(df.tail())

# Display number of rows and columns
print(df.shape)

# Display column names
print(df.columns)

# Display data types
print(df.dtypes)

# Display basic information
print(df.info())
# Step 2: Find duplicate records

duplicate_count = df.duplicated().sum()

print("Total duplicate rows:", duplicate_count)

# Display duplicate records
duplicates = df[df.duplicated()]

print(duplicates)

# Remove duplicate records
df_clean = df.drop_duplicates()

print("Original rows:", len(df))
print("Rows after removing duplicates:", len(df_clean))

# STEP 3: CHECK INVALID DATES

# Convert date column into datetime format
df_clean["date"] = pd.to_datetime(
    df_clean["date"],
    format="%Y-%m-%d",
    errors="coerce"
)

# Find invalid dates
invalid_dates = df_clean[df_clean["date"].isna()]

# Display invalid dates
print("Invalid date records:")
print(invalid_dates)

# Count invalid dates
print("Total invalid dates:", len(invalid_dates))

# STEP 3: CHECK INVALID DATES

df_clean["date"] = pd.to_datetime(
    df_clean["date"],
    format="%Y-%m-%d",
    errors="coerce"
)

invalid_dates = df_clean[df_clean["date"].isna()]

print("Invalid date records:")
print(invalid_dates)

print("Total invalid dates:", len(invalid_dates))

# STEP 4: CHECK MISSING UNIT PRICES

missing_prices = df_clean[df_clean["unit_price"].isna()]

print("Records with missing prices:")
print(missing_prices)

print("Total missing prices:", len(missing_prices))

# STEP 5: SEPARATE CLEAN AND QUARANTINED RECORDS

invalid_date_mask = df_clean["date"].isna()

missing_price_mask = df_clean["unit_price"].isna()

# Combine both conditions
quarantine_mask = invalid_date_mask | missing_price_mask

# Separate records
quarantined_records = df_clean[quarantine_mask].copy()

clean_records = df_clean[~quarantine_mask].copy()

# Display results
print("Total quarantined records:", len(quarantined_records))
print("Total clean records:", len(clean_records))

print("Clean records:")
print(clean_records.head())

print("Quarantined records:")
print(quarantined_records)

# STEP 6: CALCULATE TRANSACTION VALUE

clean_records["transaction_value"] = (
    clean_records["quantity"] * clean_records["unit_price"]
).where(clean_records["returned"] == 0)

print("Transaction values:")
print(clean_records[
    ["order_id", "quantity", "unit_price", "returned", "transaction_value"]
].head(10))

# STEP 7: STANDARDIZE CATEGORY NAMES

clean_records["category"] = (
    clean_records["category"].str.strip().str.title()
)

print("Standardized categories:")
print(clean_records["category"].value_counts())

# STEP 8: SAVE CLEANED DATA

clean_records.to_csv("retail-sales-clean.csv", index=False)

quarantined_records.to_csv("quarantined-records.csv", index=False)

print("Cleaned data saved successfully!")
print("Quarantined records saved successfully!")

print("Clean records:", len(clean_records))
print("Quarantined records:", len(quarantined_records))

# STEP 9: CREATE QUALITY LOG

quality_log = pd.DataFrame({
    "Issue": [
        "Original records",
        "Duplicate records removed",
        "Invalid dates",
        "Missing unit prices",
        "Clean records",
        "Quarantined records"
    ],
    "Count": [
        len(df),
        duplicate_count,
        len(invalid_dates),
        len(missing_prices),
        len(clean_records),
        len(quarantined_records)
    ],
    "Action": [
        "Loaded original dataset",
        "Removed exact duplicate rows",
        "Moved records to quarantine",
        "Moved records to quarantine",
        "Saved cleaned records",
        "Saved separately for review"
    ]
})

quality_log.to_csv("quality-log.csv", index=False)

print("Quality log saved successfully!")
print(quality_log)