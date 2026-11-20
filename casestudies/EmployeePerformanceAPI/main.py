from fastapi import FastAPI,Depends
from sqlalchemy.orm import Session

from config.database import (
    engine,
    Base,
    get_db
)

from models.employeeperformance_model import EmployeePerformance

from schema.employeeperformance_schema import (
    EmployeePerformanceCreate,
    EmployeePerformanceResponse,
    EmployeePerformanceUpdate
)

from services.employeeperformance_service import *

app = FastAPI(
    title="Employee Performance API"
)

Base.metadata.create_all(bind=engine)


@app.post(
    "/employees",
    response_model=EmployeePerformanceResponse
)
def create_employee_record(
        employee:EmployeePerformanceCreate,
        db:Session = Depends(get_db)
):
    return create_employee(
        db,
        employee
    )


@app.get("/employees")
def get_all(
    skip:int=0,
    limit:int=10,
    db:Session=Depends(get_db)
):
    return get_all_employees(
        db,
        skip,
        limit
    )


@app.get(
    "/employees/{employee_id}",
    response_model=EmployeePerformanceResponse
)
def get_employee(
        employee_id:int,
        db:Session=Depends(get_db)
):
    return get_employee_by_id(
        db,
        employee_id
    )


@app.put(
    "/employees/{employee_id}"
)
def update_employee_record(
        employee_id:int,
        employee:EmployeePerformanceUpdate,
        db:Session=Depends(get_db)
):
    return update_employee(
        employee_id,
        employee,
        db
    )



@app.delete(
    "/employees/{employee_id}"
)
def delete_employee_record(
        employee_id:int,
        db:Session=Depends(get_db)
):
    return delete_employee(
        employee_id,
        db
    )


@app.get(
    "/employees/department/{department}"
)
def department_filter(
        department:str,
        db:Session=Depends(get_db)
):
    return get_by_department(
        department,
        db
    )




@app.get(
    "/employees/high-performers"
)
def high_rating(
        db:Session=Depends(get_db)
):
    return high_performers(db)



@app.get(
    "/employees/average-rating"
)
def average_rating(
        db:Session=Depends(get_db)
):
    return average_department_rating(db)


@app.get(
    "/employees/top-five"
)
def top_five(
        db:Session=Depends(get_db)
):
    return top_five_employees(db)


@app.get(
    "/employees/classification"
)
def classification(
        db:Session=Depends(get_db)
):
    return classify_employees(db)


