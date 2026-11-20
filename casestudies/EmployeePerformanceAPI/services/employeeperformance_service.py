from sqlalchemy.orm import Session
from sqlalchemy import func
from fastapi import HTTPException
from models.employeeperformance_model import EmployeePerformance
from config.logger import logger
from sqlalchemy.exc import SQLAlchemyError

def create_employee(db:Session,data):

    existing = db.get(
        EmployeePerformance,
        data.employee_id
    )

    if existing:
        logger.warning(
            f"Duplicate Employee ID {data.employee_id}"
        )

        raise HTTPException(
            status_code=409,
            detail="Employee ID already exists"
        )

    try:

        employee = EmployeePerformance(
            **data.model_dump()
        )

        db.add(employee)
        db.commit()
        db.refresh(employee)

        logger.info(
            f"Employee Created {employee.employee_id}"
        )

        return employee

    except SQLAlchemyError:

        db.rollback()

        logger.exception(
            "Database Error During Create"
        )

        raise HTTPException(
            status_code=500,
            detail="Unable to create employee record"
        )

def get_all_employees(
        db:Session,
        skip:int,
        limit:int
):

    return db.query(
        EmployeePerformance
    ).offset(skip).limit(limit).all()


def get_employee_by_id(
        db:Session,
        employee_id:int
):

    employee = db.get(
        EmployeePerformance,
        employee_id
    )

    if not employee:

        logger.warning(
            f"Employee {employee_id} Not Found"
        )

        raise HTTPException(
            status_code=404,
            detail="Employee not found"
        )

    return employee


def update_employee(
        employee_id:int,
        data,
        db:Session
):

    employee = db.get(
        EmployeePerformance,
        employee_id
    )

    if not employee:
        raise HTTPException(
            status_code=404,
            detail="Employee not found"
        )

    try:

        employee.performance_rating = data.performance_rating
        employee.attendance_percentage = data.attendance_percentage
        employee.projects_completed = data.projects_completed

        db.commit()
        db.refresh(employee)

        logger.info(
            f"Employee Updated {employee_id}"
        )

        return employee

    except SQLAlchemyError:

        db.rollback()

        logger.exception(
            "Update Failed"
        )

        raise HTTPException(
            status_code=500,
            detail="Unable to update record"
        )

def delete_employee(
    employee_id:int,
    db:Session
):

    employee = db.get(
        EmployeePerformance,
        employee_id
    )

    if not employee:

        logger.warning(
            f"Delete Failed {employee_id}"
        )

        raise HTTPException(
            status_code=404,
            detail="Employee not found"
        )

    db.delete(employee)
    db.commit()

    logger.info(
        f"Employee Deleted {employee_id}"
    )

    return {
        "message":"Employee deleted successfully"
    }

def get_by_department(
        department:str,
        db:Session
):

    return db.query(
        EmployeePerformance
    ).filter(
        EmployeePerformance.department == department
    ).all()



def high_performers(db:Session):

    return db.query(
        EmployeePerformance
    ).filter(
        EmployeePerformance.performance_rating >=4
    ).all()


def average_department_rating(
        db:Session
):

    return db.query(
        EmployeePerformance.department,
        func.avg(
            EmployeePerformance.performance_rating
        ).label("average_rating")
    ).group_by(
        EmployeePerformance.department
    ).all()



def average_department_rating(
        db:Session
):

    return db.query(
        EmployeePerformance.department,
        func.avg(
            EmployeePerformance.performance_rating
        ).label("average_rating")
    ).group_by(
        EmployeePerformance.department
    ).all()

def top_five_employees(
        db:Session
):

    return db.query(
        EmployeePerformance
    ).order_by(
        EmployeePerformance.performance_rating.desc()
    ).limit(5).all()


def classify_employees(
        db:Session
):

    employees = db.query(
        EmployeePerformance
    ).all()

    result=[]

    for emp in employees:

        if emp.performance_rating >= 4.5:
            category = "Outstanding"

        elif emp.performance_rating >= 3.5:
            category = "Good"

        else:
            category = "Needs Improvement"

        result.append({

            "employee_id":emp.employee_id,
            "employee_name":emp.employee_name,
            "rating":emp.performance_rating,
            "category":category

        })

    return result



