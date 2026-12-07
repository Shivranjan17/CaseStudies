import pandas as pd


managers = pd.DataFrame({
    "manager_id": ["M001","M002","M003","M004","M005","M006","M007","M008","M009","M010",
                   "M011","M012","M013","M014","M015","M016","M017","M018","M019","M020"],
    
    "manager_name": ["Amit Sharma","Priya Nair","Rahul Mehta","Neha Kapoor","Vikram Singh",
                     "Anjali Rao","Karan Shah","Sneha Iyer","Rohit Verma","Pooja Gupta",
                     "Arjun Patel","Meera Joshi","Nikhil Das","Ritu Malhotra","Sanjay Kulkarni",
                     "Kavita Menon","Dev Bansal","Isha Sethi","Manish Yadav","Tanya Bose"],
    
    "department": ["IT","HR","Finance","Sales","Operations",
                   "IT","HR","Finance","Sales","Operations",
                   "IT","HR","Finance","Sales","Operations",
                   "IT","HR","Finance","Sales","Operations"],
    
    "city": ["Pune","Bengaluru","Kolkata","Mumbai","Hyderabad",
             "Jaipur","Delhi","Chennai","Pune","Bengaluru",
             "Kolkata","Mumbai","Hyderabad","Jaipur","Delhi",
             "Chennai","Pune","Bengaluru","Kolkata","Mumbai"],
    
    "salary_inr": [85000,88500,92000,95500,99000,
                   102500,106000,109500,113000,116500,
                   120000,123500,127000,130500,134000,
                   137500,141000,144500,148000,151500]
})

employees = pd.DataFrame({
    "emp_id": ["E001","E002","E003","E004","E005","E006","E007","E008","E009","E010",
               "E011","E012","E013","E014","E015","E016","E017","E018","E019","E020"],
    
    "employee_name": ["Aarav Kumar","Diya Shah","Aditya Jain","Sara Khan","Rohan Gupta",
                      "Ananya Das","Kabir Sinha","Ishita Rao","Varun Nair","Simran Kaur",
                      "Yash Patel","Nisha Verma","Harsh Mehta","Tara Kapoor","Om Prakash",
                      "Riya Sen","Akash Singh","Maya Iyer","Sahil Bansal","Pallavi Joshi"],
    
    "department": ["IT","Finance","Operations","HR","Sales",
                   "IT","Finance","Operations","HR","Sales",
                   "IT","Finance","Operations","HR","Sales",
                   "IT","Finance","Operations","HR","Sales"],
    
    "city": ["Delhi","Jaipur","Hyderabad","Mumbai","Kolkata",
             "Bengaluru","Pune","Chennai","Delhi","Jaipur",
             "Hyderabad","Mumbai","Kolkata","Bengaluru","Pune",
             "Chennai","Delhi","Jaipur","Hyderabad","Mumbai"],
    
    "manager_id": ["M001","M008","M015","M002","M009",
                   "M016","M003","M010","M017","M004",
                   "M011","M018","M005","M012","M019",
                   "M006","M013","M020","M007","M014"],
    
    "salary_inr": [32000,33750,35500,37250,39000,
                   40750,42500,44250,46000,47750,
                   49500,51250,53000,54750,56500,
                   58250,60000,61750,63500,65250]
})

print("Managers DataFrame:")
print(managers)

print("\nEmployees DataFrame:")
print(employees)


result = pd.merge(
    employees,managers,on="manager_id",how="inner")

result=result[["emp_id","employee_name","manager_id","manager_name"]]
print(result)




emp_count_avg  = employees.groupby("department")["salary_inr"].agg(["count","mean"])
print(emp_count_avg)

highest_paid=employees.groupby("department")["salary_inr"].max()
print(highest_paid)


count=employees.groupby("manager_id")["emp_id"].count()
print(count)


max_salary= employees.groupby("department")["salary_inr"].max()["IT"]
print(max_salary)

avg_salary = employees.groupby("department")["salary_inr"].mean()
print(avg_salary)

print(managers[~managers["manager_id"].isin(employees["manager_id"])])

emp_count = employees.groupby("department").size()
mgr_count = managers.groupby("department").size()

total = emp_count + mgr_count

print(total)

dept_salary = employees.groupby("department")["salary_inr"].sum()

print(dept_salary.idxmax())

emp_salary = employees.groupby("department")["salary_inr"].sum()
mgr_salary = managers.groupby("department")["salary_inr"].sum()

total_salary = emp_salary + mgr_salary

print(total_salary)
print("Department:", total_salary.idxmax())


same_mgr = employees.groupby("manager_id").filter(
    lambda x: len(x) > 1
)

print(same_mgr[["emp_id", "employee_name", "manager_id"]])
#Find employees whose city differs from their manager’s city. 
#Display managers with salary more than the department average
#Find employees who report to a manager in a different city