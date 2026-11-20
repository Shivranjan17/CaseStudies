from pydantic import BaseModel
from typing import List


class EmployeeRequest(BaseModel):
    employee_name: str
    reviewer_name: str
    project_name: str
    performance_rating: int
    feedback: str


class EmployeeResponse(BaseModel):
    employee_name: str
    sentiment: str
    performance_level: str
    strengths: List[str]
    improvement_areas: List[str]
    development_recommendations: List[str]
    overall_summary: str
    suggested_action: str