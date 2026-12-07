import pandas as pd

employeesales_df=pd.read_csv("Employee_Sales.csv")
print("---------------Original Data Set-----------")
print(employeesales_df)

print("Total Records :",len(employeesales_df))
print("============================================")


# for col in employeesales_df.columns:
#     employeesales_df[col]=employeesales_df[col].str.strip()

# employeesales_df=employeesales_df.replace("",pd.NA)
# print(employeesales_df)

 
print("Shape : ",employeesales_df.shape)
print("============================================")
 
print("Columns : ",employeesales_df.info())
print("============================================")
 
print("Description :",employeesales_df.describe())
print("============================================")




print("Missing Values : ",employeesales_df.isna().sum())
print("=========================================")

print("Missing Values : ",employeesales_df.isnull().sum())
print("=========================================")

print(" Duplicate Emp id  : ",employeesales_df.duplicated())

print("Duplicate Employee: ")
df_duplicate_record=employeesales_df[employeesales_df.duplicated()]
print(df_duplicate_record)


print("Identify null employees ID:")
df_null_emp_id=employeesales_df["Emp_ID"].isna()
print(df_null_emp_id)

print("Print dataframe Identify null employees ID:")
df_null_emp_id=employeesales_df[employeesales_df["Emp_ID"].isna()]
print(df_null_emp_id)


print("Invalid Dates :")
df_invaliddate=employeesales_df[employeesales_df["Joining_Date"].isna()]
print(df_invaliddate)


print("Rejected joining data")
df_invaliddate=pd.to_datetime(employeesales_df["Joining_Date"] ,errors="coerce")

print(df_invaliddate)

print("Fixing Joining data from Today")
employeesales_df["Joining_Date"]=pd.to_datetime(employeesales_df["Joining_Date"],errors="coerce",format="%Y-%m-%d").fillna(pd.Timestamp.today().normalize())
print(employeesales_df)

print("Rejected Records Invalid Salary")
invalid_sal=employeesales_df[employeesales_df["Salary"]<0]
print(invalid_sal)


print("Fixing invalid salary to normal ")

fixed_sal=employeesales_df["Salary"].abs().fillna(0)
print(fixed_sal)


employeesales_df["Salary"]=employeesales_df["Salary"].abs().fillna(0)
print(employeesales_df)


print("name Length >=30")
name=employeesales_df[employeesales_df["Name"].str.len()>=30]
print(name)

employeesales_df.loc[employeesales_df["Name"].str.len()>=30,"Name"]="Shivranjan Pathak"
print(employeesales_df)
#Clean ABC in MonthlySales before this operation 

# Clean Monthly_Sales column

print("Invalid Monthly Sales Records")

employeesales_df["Monthly_Sales"] = pd.to_numeric(
    employeesales_df["Monthly_Sales"],
    errors="coerce"
)

invalid_sales = employeesales_df[
    employeesales_df["Monthly_Sales"].isna()
]

print(invalid_sales)

print("=========================================")

print("Fix Invalid Monthly Sales")

employeesales_df["Monthly_Sales"] = employeesales_df["Monthly_Sales"].fillna(0)

print(employeesales_df[["Emp_ID", "Monthly_Sales"]])

print("=========================================")

print("Derive Sales Category")


def derive_column(monthly_sales):

    if monthly_sales >= 120000:
        return "Platinum"

    elif monthly_sales >= 100000 and monthly_sales < 120000:
        return "Gold"

    elif monthly_sales >= 75000 and monthly_sales < 100000:
        return "Silver"

    else:
        return "Bronze"


employeesales_df["Sales_Category"] = employeesales_df["Monthly_Sales"].apply(
    derive_column
)

print(
    employeesales_df[
        ["Emp_ID", "Name", "Monthly_Sales", "Sales_Category"]
    ]
)

















































































































































































