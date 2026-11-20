from pydantic import BaseModel, Field
from typing import Optional

class EmployeePerformanceCreate(BaseModel):

    employee_id:int

    employee_name:str

    department:str

    designation:str

    salary:float = Field(gt=0)

    performance_rating:float = Field(ge=1,le=5)

    projects_completed:int = Field(ge=0)

    attendance_percentage:float = Field(ge=0,le=100)

    review_year:int


class EmployeePerformanceResponse(EmployeePerformanceCreate):

    class Config:
        from_attributes = True


class EmployeePerformanceUpdate(BaseModel):

    performance_rating: float = Field(
        ge=1,
        le=5
    )

    attendance_percentage: float = Field(
        ge=0,
        le=100
    )

    projects_completed: int = Field(
        ge=0
    )