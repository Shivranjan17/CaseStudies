from fastapi import FastAPI

from models.ai_model import (
    EmployeeRequest,
    EmployeeResponse
)

from services.llm_service import (
    analyze_employee
)

app = FastAPI(
    title="Employee Performance Feedback AI",
    version="1.0.0"
)


@app.get("/")
def home():

    return {
        "message": "Employee Performance Feedback AI Running"
    }


@app.post(
    "/api/v1/analyze-employee",
    response_model=EmployeeResponse
)
def analyze_feedback(
    request: EmployeeRequest
):

    result = analyze_employee(request)

    return result