
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

# Set project paths
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_FILE = BASE_DIR / "data" / "clean_data.csv"
FIGURES_DIR = BASE_DIR / "reports" / "figures"

# Create figures folder if it does not exist
FIGURES_DIR.mkdir(parents=True, exist_ok=True)

# Load cleaned employee dataset
df = pd.read_csv(DATA_FILE)

# Consistent chart style
sns.set_theme(style="whitegrid")
plt.rcParams["figure.figsize"] = (10, 6)

print("Employee dataset loaded successfully!")
print("Dataset shape:", df.shape)

# 1. BAR CHART: Average salary by department
department_salary = (
    df.groupby("Department")["Salary_INR"]
    .mean()
    .sort_values(ascending=False)
)

plt.figure()
department_salary.plot(kind="bar", color="steelblue")

plt.title("Average Salary by Department")
plt.xlabel("Department")
plt.ylabel("Average Salary (INR)")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig(FIGURES_DIR / "1_department_salary_bar.png", dpi=300)
plt.show()
plt.close()

print("Insight: The IT department has the highest average salary.")

# 2. HISTOGRAM: Salary distribution
plt.figure()

plt.hist(
    df["Salary_INR"],
    bins=10,
    color="orange",
    edgecolor="black"
)

plt.title("Employee Salary Distribution")
plt.xlabel("Salary (INR)")
plt.ylabel("Number of Employees")
plt.tight_layout()
plt.savefig(FIGURES_DIR / "2_salary_histogram.png", dpi=300)
plt.show()
plt.close()

print("Insight: The histogram shows how employee salaries are distributed.")

# 3. SCATTER PLOT: Experience vs Salary
plt.figure()

sns.scatterplot(
    data=df,
    x="Experience_Years",
    y="Salary_INR",
    hue="Department",
    s=70
)

plt.title("Work Experience vs Salary")
plt.xlabel("Experience (Years)")
plt.ylabel("Salary (INR)")
plt.legend(title="Department", bbox_to_anchor=(1.02, 1))
plt.tight_layout()
plt.savefig(FIGURES_DIR / "3_experience_salary_scatter.png", dpi=300)
plt.show()
plt.close()

print("Insight: Experience and salary have a very weak positive relationship in this dataset.")

# 4. LINE CHART: Average salary by experience
experience_salary = (
    df.groupby("Experience_Years")["Salary_INR"]
    .mean()
    .sort_index()
)

plt.figure()

plt.plot(
    experience_salary.index,
    experience_salary.values,
    marker="o",
    color="green",
    label="Average Salary"
)

plt.title("Average Salary by Years of Experience")
plt.xlabel("Experience (Years)")
plt.ylabel("Average Salary (INR)")
plt.legend()
plt.tight_layout()
plt.savefig(FIGURES_DIR / "4_experience_salary_line.png", dpi=300)
plt.show()
plt.close()

print("Insight: This line chart shows how average salary varies across experience levels.")

# 5. HEATMAP: Correlation between numerical columns
numeric_columns = [
    "Age",
    "Salary_INR",
    "Experience_Years",
    "Performance_Rating",
    "Monthly_Sales_INR"
]

correlation = df[numeric_columns].corr()

plt.figure(figsize=(9, 6))

sns.heatmap(
    correlation,
    annot=True,
    cmap="coolwarm",
    fmt=".2f",
    linewidths=0.5
)

plt.title("Employee Data Correlation Heatmap")
plt.tight_layout()
plt.savefig(FIGURES_DIR / "5_correlation_heatmap.png", dpi=300)
plt.show()
plt.close()

print("\nTASK 3 VISUALISATIONS COMPLETED!")
print("All five charts saved in:", FIGURES_DIR)
