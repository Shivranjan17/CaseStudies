import pandas as pd
import numpy as np

# Load employee and project CSV files
employees = pd.read_csv("coforge_employees_50.csv")
projects = pd.read_csv("coforge_projects.csv")

# 1. Load the employee CSV into a DataFrame
print("\n1. Employee Data")
print(employees)

# 2. Display the first five and last five rows
print("\n2. First Five Rows")
print(employees.head())

print("\nLast Five Rows")
print(employees.tail())

# 3. Show shape, column names and data types
print("\n3. Shape")
print(employees.shape)

print("\nColumn Names")
print(employees.columns)

print("\nData Types")
print(employees.dtypes)

# 4. Run info() and describe()
print("\n4. Info")
employees.info()

print("\nDescribe")
print(employees.describe())

# 5. Select EmployeeName, Department, Salary and PerformanceRating
print("\n5. Selected Columns")
print(employees[["EmployeeName", "Department", "Salary", "PerformanceRating"]])

# 6. Calculate minimum, maximum and mean salary
print("\n6. Salary Statistics")
print("Minimum Salary:", employees["Salary"].min())
print("Maximum Salary:", employees["Salary"].max())
print("Mean Salary:", employees["Salary"].mean())

# 7. Calculate total annual salary expenditure
print("\n7. Total Salary Expenditure")
print(employees["Salary"].sum())

# 8. Identify the youngest and oldest employees
print("\n8. Youngest Employee")
print(employees.loc[employees["Age"].idxmin()])

print("\nOldest Employee")
print(employees.loc[employees["Age"].idxmax()])

# 9. Count employees in each department
print("\n9. Department Counts")
print(employees["Department"].value_counts())

# 10. Count employees in each office location
print("\n10. Location Counts")
print(employees["Location"].value_counts())

# 11. List unique designations and their counts
print("\n11. Designation Counts")
print(employees["Designation"].value_counts())

# 12. Filter employees with Salary above 1000000
print("\n12. Employees Salary > 1000000")
print(employees[employees["Salary"] > 1000000])

# 13. Filter employees with PerformanceRating >= 4
print("\n13. Employees with Rating >= 4")
print(employees[employees["PerformanceRating"] >= 4])

# 14. Sort by Salary from highest to lowest
salary_sorted = employees.sort_values(by="Salary", ascending=False)

print("\n14. Salary Sorted Descending")
print(salary_sorted)

# 15. Display the five highest-paid employees
print("\n15. Top 5 Highest Paid Employees")
print(salary_sorted.head(5))

# 16. Find mean salary by department
print("\n16. Mean Salary by Department")
print(employees.groupby("Department")["Salary"].mean())

# 17. Find minimum and maximum salary by designation
print("\n17. Salary Range by Designation")
print(employees.groupby("Designation")["Salary"].agg(["min", "max"]))

# 18. Find mean performance rating by location
print("\n18. Mean Performance Rating by Location")
print(employees.groupby("Location")["PerformanceRating"].mean())

# 19. Count employees grouped by Department and Gender
print("\n19. Department and Gender Counts")
print(employees.groupby(["Department", "Gender"]).size())

# 20. ExperienceYears > 5 and PerformanceRating >= 4
print("\n20. Experienced High Performers")
print(
    employees[
        (employees["ExperienceYears"] > 5) &
        (employees["PerformanceRating"] >= 4)
    ]
)

# 21. Use isin() to filter employees from selected locations
selected_locations = ["Pune", "Mumbai", "Noida"]

print("\n21. Selected Locations")
print(employees[employees["Location"].isin(selected_locations)])

# 22. Create SalaryCategory
employees["SalaryCategory"] = pd.cut(
    employees["Salary"],
    bins=[0, 600000, 1000000, np.inf],
    labels=["Low", "Medium", "High"]
)

print("\n22. Salary Category")
print(employees[["EmployeeName", "Salary", "SalaryCategory"]])

# 23. Create PerformanceCategory
employees["PerformanceCategory"] = pd.cut(
    employees["PerformanceRating"],
    bins=[0, 2.5, 3.5, 5],
    labels=["Low", "Medium", "High"]
)

print("\n23. Performance Category")
print(employees[["EmployeeName", "PerformanceRating", "PerformanceCategory"]])

# 24. Calculate salary per year of experience
employees["SalaryPerExperience"] = np.where(
    employees["ExperienceYears"] == 0,
    0,
    employees["Salary"] / employees["ExperienceYears"]
)

print("\n24. Salary Per Year of Experience")
print(employees[["EmployeeName", "SalaryPerExperience"]])

# 25. Calculate total Salary and Bonus by department
print("\n25. Total Salary and Bonus by Department")
print(
    employees.groupby("Department")[["Salary", "Bonus"]].sum()
)

# 26. Average TrainingHours by department
print("\n26. Average Training Hours")
print(
    employees.groupby("Department")["TrainingHours"].mean()
)

# 27. Employees with LeaveDays > 15
print("\n27. Leave Days Greater Than 15")
print(employees[employees["LeaveDays"] > 15])

# 28. Correlation between Salary and ExperienceYears
print("\n28. Correlation Salary and Experience")
print(
    employees["Salary"].corr(employees["ExperienceYears"])
)

# 29. Correlation between TrainingHours and PerformanceRating
print("\n29. Correlation Training and Performance")
print(
    employees["TrainingHours"].corr(employees["PerformanceRating"])
)

# 30. Group by Department and Designation
print("\n30. Department and Designation Analysis")
print(
    employees.groupby(["Department", "Designation"])
    .agg(
        HeadCount=("EmployeeID", "count"),
        AverageSalary=("Salary", "mean")
    )
)

# 31. Use agg() for salary statistics
print("\n31. Salary Statistics by Department")
print(
    employees.groupby("Department")["Salary"]
    .agg(
        Count="count",
        Minimum="min",
        Maximum="max",
        Mean="mean",
        Median="median"
    )
)

# 32. Pivot table of average salary by Department and Location
print("\n32. Average Salary Pivot Table")
print(
    pd.pivot_table(
        employees,
        values="Salary",
        index="Department",
        columns="Location",
        aggfunc="mean"
    )
)

# 33. Crosstab of Department and WorkMode
print("\n33. Department vs WorkMode")
print(
    pd.crosstab(
        employees["Department"],
        employees["WorkMode"]
    )
)

# 34. Convert JoiningDate to datetime and calculate tenure
employees["JoiningDate"] = pd.to_datetime(employees["JoiningDate"])

employees["TenureYears"] = (
    pd.Timestamp.today() - employees["JoiningDate"]
).dt.days / 365

print("\n34. Employee Tenure")
print(employees[["EmployeeName", "TenureYears"]])

# 35. Inspect nulls and duplicates
print("\n35. Null Values")
print(employees.isnull().sum())

print("\nDuplicate Records")
print(employees.duplicated().sum())

employees.drop_duplicates(inplace=True)

# 36. Merge employees with projects
merged = employees.merge(
    projects,
    on="ProjectID",
    how="left"
)

print("\n36. Merged Dataset")
print(merged.head())

# 37. Compare joins
print("\n37. Join Comparison")

print(
    "Inner Join Rows:",
    employees.merge(
        projects,
        on="ProjectID",
        how="inner"
    ).shape[0]
)

print(
    "Left Join Rows:",
    employees.merge(
        projects,
        on="ProjectID",
        how="left"
    ).shape[0]
)

print(
    "Right Join Rows:",
    employees.merge(
        projects,
        on="ProjectID",
        how="right"
    ).shape[0]
)

print(
    "Outer Join Rows:",
    employees.merge(
        projects,
        on="ProjectID",
        how="outer"
    ).shape[0]
)

# 38. Employees on projects with budget above 10000000
print("\n38. Employees on High Budget Projects")

print(
    merged[
        merged["ProjectBudgetINR"] > 10000000
    ]
)

# 39. Rank employees by salary within each department
employees["SalaryRank"] = (
    employees.groupby("Department")["Salary"]
    .rank(method="dense", ascending=False)
)

print("\n39. Salary Rank")
print(employees[["EmployeeName", "Department", "SalaryRank"]])

# 40. Top three highest-paid employees per department
top3 = employees[employees["SalaryRank"] <= 3]

print("\n40. Top 3 Highest Paid Employees per Department")
print(top3)

# 41. Salary minus department average salary
employees["SalaryDiffDeptAvg"] = (
    employees["Salary"]
    - employees.groupby("Department")["Salary"].transform("mean")
)

print("\n41. Salary Difference from Department Average")
print(
    employees[
        ["EmployeeName", "Department", "SalaryDiffDeptAvg"]
    ]
)

# 42. Salary percentiles
print("\n42. Salary Percentiles")
print(
    employees["Salary"].quantile(
        [0.25, 0.50, 0.75, 0.90]
    )
)

# 43. Detect salary outliers using IQR
Q1 = employees["Salary"].quantile(0.25)
Q3 = employees["Salary"].quantile(0.75)

IQR = Q3 - Q1

salary_outliers = employees[
    (employees["Salary"] < Q1 - 1.5 * IQR)
    |
    (employees["Salary"] > Q3 + 1.5 * IQR)
]

print("\n43. Salary Outliers")
print(salary_outliers)

# 44. Weighted performance score

employees["TrainingNorm"] = (
    employees["TrainingHours"]
    / employees["TrainingHours"].max()
)

employees["ProjectsNorm"] = (
    employees["ProjectsCompleted"]
    / employees["ProjectsCompleted"].max()
)

employees["WeightedPerformanceScore"] = (
    employees["PerformanceRating"] * 0.50
    + employees["TrainingNorm"] * 0.20
    + employees["ProjectsNorm"] * 0.30
)

print("\n44. Weighted Performance Score")

print(
    employees[
        ["EmployeeName", "WeightedPerformanceScore"]
    ]
)

# 45. Create and query a MultiIndex

multi_df = employees.set_index(
    ["Department", "Location"]
)

print("\n45. MultiIndex")
print(multi_df.head())

# 46. Employee joining counts by year and quarter

employees["JoinYear"] = (
    employees["JoiningDate"].dt.year
)

employees["Quarter"] = (
    employees["JoiningDate"].dt.quarter
)

print("\n46. Joining Counts by Year and Quarter")

print(
    employees.groupby(
        ["JoinYear", "Quarter"]
    ).size()
)

# 47. Cumulative salary by department

employees = employees.sort_values(
    ["Department", "Salary"]
)

employees["CumulativeSalary"] = (
    employees.groupby("Department")["Salary"]
    .cumsum()
)

print("\n47. Cumulative Salary")

print(
    employees[
        ["EmployeeName", "Department", "CumulativeSalary"]
    ]
)

# 48. Promotion eligibility

def promotion_eligibility(row):
    if (
        row["PerformanceRating"] >= 4 and
        row["ExperienceYears"] >= 3 and
        row["ProjectsCompleted"] >= 3
    ):
        return "Eligible"
    return "Not Eligible"

employees["PromotionEligibility"] = employees.apply(
    promotion_eligibility,
    axis=1
)

print("\n48. Promotion Eligibility")

print(
    employees[
        ["EmployeeName", "PromotionEligibility"]
    ]
)

# 49. Department scorecard

department_scorecard = (
    employees.groupby("Department")
    .agg(
        EmployeeCount=("EmployeeID", "count"),
        AvgSalary=("Salary", "mean"),
        AvgPerformance=("PerformanceRating", "mean"),
        AvgTrainingHours=("TrainingHours", "mean"),
        TotalProjectsCompleted=("ProjectsCompleted", "sum")
    )
    .sort_values(
        by="AvgPerformance",
        ascending=False
    )
)

print("\n49. Department Scorecard")
print(department_scorecard)

# 50. Export datasets

employees.to_csv(
    "cleaned_employees.csv",
    index=False
)

merged.to_csv(
    "project_enriched_data.csv",
    index=False
)

department_scorecard.to_csv(
    "department_scorecard.csv"
)

top3.to_csv(
    "top_performers.csv",
    index=False
)

print("\n50. Files Exported Successfully")