
import pandas as pd
import numpy as np
from pathlib import Path

# YOHO WEEK 1 - DAY 5
# TASK 2: EXPLORATORY DATA ANALYSIS

DATA_DIR = Path("data")

# 1. Load datasets
df = pd.read_csv(DATA_DIR / "clean_data.csv")
budget = pd.read_csv(DATA_DIR / "department_budget.csv")

print("\nEMPLOYEE DATASET")
print(df.head())
print("\nDataset shape:", df.shape)

# 2. Summary statistics
print("\nSUMMARY STATISTICS")

numeric_columns = [
    "Age",
    "Salary_INR",
    "Experience_Years",
    "Performance_Rating",
    "Monthly_Sales_INR"
]

summary_stats = df[numeric_columns].agg(
    ["mean", "median", "min", "max", "std"]
).round(2)

print(summary_stats)

summary_stats.to_csv(
    DATA_DIR / "summary_statistics.csv"
)

# 3. Department analysis
print("\nDEPARTMENT ANALYSIS")

department_summary = df.groupby("Department").agg(
    Employee_Count=("EmployeeID", "count"),
    Average_Salary=("Salary_INR", "mean"),
    Median_Salary=("Salary_INR", "median"),
    Average_Age=("Age", "mean"),
    Average_Experience=("Experience_Years", "mean"),
    Average_Performance=("Performance_Rating", "mean")
).round(2)

print(department_summary)

department_summary.to_csv(
    DATA_DIR / "department_summary.csv"
)

# 4. City analysis
print("\nCITY ANALYSIS")

city_summary = df.groupby("City").agg(
    Employee_Count=("EmployeeID", "count"),
    Average_Salary=("Salary_INR", "mean"),
    Average_Age=("Age", "mean")
).round(2)

print(city_summary)

city_summary.to_csv(
    DATA_DIR / "city_summary.csv"
)

# 5. Correlation analysis
print("\nCORRELATION ANALYSIS")

correlation_matrix = df[numeric_columns].corr()

print(correlation_matrix.round(3))

upper_triangle = correlation_matrix.where(
    np.triu(
        np.ones(correlation_matrix.shape),
        k=1
    ).astype(bool)
)

top_correlations = (
    upper_triangle
    .stack()
    .sort_values(key=abs, ascending=False)
)

print("\nTOP THREE CORRELATION RELATIONSHIPS")
print(top_correlations.head(3).round(3))

correlation_matrix.to_csv(
    DATA_DIR / "correlation_matrix.csv"
)

# 6. Business questions
print("\nBUSINESS QUESTIONS AND ANSWERS")

# Question 1
department_counts = df["Department"].value_counts()

print("\nQ1. Which department has the highest number of employees?")

print(
    department_counts.idxmax(),
    "has",
    department_counts.max(),
    "employees."
)

# Question 2
average_salary = df.groupby("Department")["Salary_INR"].mean()

print("\nQ2. Which department has the highest average salary?")

print(
    average_salary.idxmax(),
    "has the highest average salary of Rs.",
    round(average_salary.max(), 2)
)

# Question 3
city_salary = df.groupby("City")["Salary_INR"].mean()

print("\nQ3. Which city has the highest average salary?")

print(
    city_salary.idxmax(),
    "has the highest average salary of Rs.",
    round(city_salary.max(), 2)
)

# Question 4
experience_salary_corr = df[
    ["Experience_Years", "Salary_INR"]
].corr().iloc[0, 1]

print("\nQ4. Is experience related to salary?")

print(
    "Correlation between experience and salary:",
    round(experience_salary_corr, 3)
)

# 7. Department budget merge
print("\nDEPARTMENT BUDGET MERGE")

df["Department_Key"] = (
    df["Department"].str.strip().str.upper()
)

budget["Department_Key"] = (
    budget["Department"].str.strip().str.upper()
)

merge_summary = df.groupby("Department").agg(
    Employee_Count=("EmployeeID", "count"),
    Average_Salary=("Salary_INR", "mean"),
    Average_Age=("Age", "mean"),
    Average_Experience=("Experience_Years", "mean")
).round(2).reset_index()

merge_summary["Department_Key"] = (
    merge_summary["Department"].str.strip().str.upper()
)

merged_data = pd.merge(
    merge_summary,
    budget,
    on="Department_Key",
    how="left",
    suffixes=("", "_Budget")
)

merged_data = merged_data.drop(
    columns=["Department_Key", "Department_Budget"],
    errors="ignore"
)

merged_data = merged_data.rename(
    columns={"Department": "Department"}
)

print(merged_data)

merged_data.to_csv(
    DATA_DIR / "merged_department_budget.csv",
    index=False
)

missing_budgets = merged_data["Annual_Budget_INR"].isna().sum()

print("\nDepartments without budget:", missing_budgets)

# 8. Bonus pivot table
print("\nBONUS: DEPARTMENT AND CONTRACT TYPE PIVOT TABLE")

pivot_table = pd.pivot_table(
    df,
    index="Department",
    columns="Contract_Type",
    values="EmployeeID",
    aggfunc="count",
    fill_value=0
)

print(pivot_table)

pivot_table.to_csv(
    DATA_DIR / "department_contract_pivot.csv"
)

# 9. Save business question answers
business_results = pd.DataFrame({
    "Business_Question": [
        "Department with highest employee count",
        "Department with highest average salary",
        "City with highest average salary",
        "Experience and salary correlation"
    ],
    "Result": [
        f"{department_counts.idxmax()} - {department_counts.max()} employees",
        f"{average_salary.idxmax()} - Rs. {average_salary.max():.2f}",
        f"{city_salary.idxmax()} - Rs. {city_salary.max():.2f}",
        round(experience_salary_corr, 3)
    ]
})

business_results.to_csv(
    DATA_DIR / "business_questions_answers.csv",
    index=False
)

print("\nTASK 2 COMPLETED SUCCESSFULLY!")
print("All analysis files saved in the data folder.")

