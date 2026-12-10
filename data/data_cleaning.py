
import pandas as pd

# Load the raw employee dataset
df = pd.read_csv("data/raw_employee_data.csv")

# Display first 5 rows
print("FIRST FIVE ROWS")
print(df.head())

# Dataset dimensions
print("\nDATASET SHAPE")
print(df.shape)

# Column information
print("\nDATASET INFORMATION")
print(df.info())

# Missing values
print("\nMISSING VALUES")
print(df.isnull().sum())

# Duplicate records
print("\nDUPLICATE RECORDS")
print(df.duplicated().sum())



# TASK 1: DATA CLEANING

# Save original dataset statistics
before_rows = len(df)
before_missing = int(df.isnull().sum().sum())
before_duplicates = int(df.duplicated().sum())

# 1. Remove duplicate records
df = df.drop_duplicates().copy()

# 2. Standardise text columns
text_columns = [
    "Name", "Department", "City",
    "Gender", "Contract_Type", "Attrition"
]

for col in text_columns:
    df[col] = df[col].astype("string").str.strip().str.title()

# 3. Convert numeric columns
numeric_columns = [
    "Age", "Salary_INR", "Experience_Years",
    "Performance_Rating", "Monthly_Sales_INR"
]

for col in numeric_columns:
    df[col] = pd.to_numeric(df[col], errors="coerce")

# 4. Convert hire date
df["Hire_Date"] = pd.to_datetime(
    df["Hire_Date"],
    format="mixed",
    errors="coerce",
    dayfirst=True
)

# 5. Fill missing numeric values with median
for col in numeric_columns:
    df[col] = df[col].fillna(df[col].median())

# 6. Fill missing categorical values with mode
categorical_columns = [
    "City", "Gender", "Department", "Contract_Type"
]

for col in categorical_columns:
    df[col] = df[col].fillna(df[col].mode()[0])

# 7. Handle missing names and dates
df["Name"] = df["Name"].fillna("Unknown")

# Keep missing Hire_Date values as NaT and flag them
df["Hire_Date_Missing"] = df["Hire_Date"].isna()

# 8. Display after-cleaning summary
after_rows = len(df)
after_missing = int(df.isnull().sum().sum())
after_duplicates = int(df.duplicated().sum())

summary = pd.DataFrame({
    "Metric": ["Rows", "Missing Values", "Duplicates"],
    "Before Cleaning": [
        before_rows, before_missing, before_duplicates
    ],
    "After Cleaning": [
        after_rows, after_missing, after_duplicates
    ]
})

print("\nBEFORE AND AFTER CLEANING")
print(summary)

# 9. Save cleaned dataset
df.to_csv("data/clean_data.csv", index=False)

summary.to_csv("data/cleaning_summary.csv", index=False)

print("\nCleaned dataset saved successfully!")



# OUTLIER DETECTION USING IQR

outlier_columns = [
    "Age",
    "Salary_INR",
    "Experience_Years",
    "Monthly_Sales_INR"
]

print("\nOUTLIER DETECTION USING IQR")

for col in outlier_columns:

    Q1 = df[col].quantile(0.25)
    Q3 = df[col].quantile(0.75)

    IQR = Q3 - Q1

    lower_limit = Q1 - (1.5 * IQR)
    upper_limit = Q3 + (1.5 * IQR)

    outliers = df[
        (df[col] < lower_limit) |
        (df[col] > upper_limit)
    ]

    print(f"\nColumn: {col}")
    print("Lower limit:", lower_limit)
    print("Upper limit:", upper_limit)
    print("Outlier count:", len(outliers))

    if len(outliers) > 0:
        print(outliers[["EmployeeID", col]])



# HANDLE EXTREME / INVALID OUTLIERS


print("\nHANDLING EXTREME OUTLIERS")

# Age above 100 is considered implausible
age_median = df["Age"].median()
df.loc[df["Age"] > 100, "Age"] = age_median

# Salary above 1 crore is considered an invalid extreme value
salary_median = df["Salary_INR"].median()
df.loc[df["Salary_INR"] > 1000000, "Salary_INR"] = salary_median

# Experience above 50 years is considered implausible
experience_median = df["Experience_Years"].median()
df.loc[df["Experience_Years"] > 50, "Experience_Years"] = experience_median

# Monthly sales above 10 lakh are treated as extreme data errors
sales_median = df["Monthly_Sales_INR"].median()
df.loc[df["Monthly_Sales_INR"] > 1000000, "Monthly_Sales_INR"] = sales_median

print("Extreme outliers handled using median replacement.")

print("\nCHECK AFTER OUTLIER HANDLING")
print(df[[
    "Age", "Salary_INR",
    "Experience_Years", "Monthly_Sales_INR"
]].describe())


# Save final cleaned dataset
df.to_csv("data/clean_data.csv", index=False)

summary.to_csv("data/cleaning_summary.csv", index=False)

print("\nFinal cleaned dataset saved successfully!")

print("\nFINAL DATASET VERIFICATION")

print("Shape:", df.shape)
print("Missing values:", df.isnull().sum().sum())
print("Duplicates:", df.duplicated().sum())
print("\nData types:")
print(df.dtypes)

print("\nMissing date flags:")
print(df["Hire_Date_Missing"].sum())

