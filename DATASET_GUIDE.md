# Yoho Week 1 - Day 5: Practice Dataset

IMPORTANT: This is synthetic practice data, not real employee or company data.

## Files
- data/raw_employee_data.csv: intentionally imperfect employee dataset for cleaning and analysis.
- data/department_budget.csv: second table for the pandas merge requirement.

## Dataset
210 rows (200 generated records plus 10 exact duplicate rows); 13 columns:
EmployeeID, Name, Department, City, Gender, Age, Salary_INR, Experience_Years, Hire_Date, Contract_Type, Attrition, Performance_Rating, Monthly_Sales_INR.

## Deliberate quality issues
Missing values; exact duplicate rows; inconsistent capitalization and extra spaces; numeric values stored as text and a few 'unknown' strings; mixed date formats; implausible outliers in Age, Salary_INR, Experience_Years and Monthly_Sales_INR.

## Suggested cleaning decisions to evaluate and document
- Remove exact duplicate rows.
- Standardise categorical text.
- Convert numeric columns with pd.to_numeric(errors='coerce').
- Parse Hire_Date consistently.
- Consider median imputation for numeric fields and mode or an explicit Unknown category for categorical fields.
- Investigate IQR outliers. Do not automatically remove every outlier; justify each decision.
- Keep EmployeeID as an identifier.

## Possible business questions
1. Which department has the largest headcount?
2. Which department has the highest average salary?
3. Which city has the highest average salary?
4. How does average salary vary by contract type?
5. What is the attrition rate by department?
6. Is experience associated with salary?
7. How do performance ratings compare by department?

Use groupby().agg(), df.corr(numeric_only=True), pd.merge(), and pd.pivot_table() as required by the assignment.
