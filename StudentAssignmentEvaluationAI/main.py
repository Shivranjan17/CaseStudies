from fastapi import FastAPI

from models.ai_model import (
    AssignmentRequest,
    AssignmentResponse
)

from services.llm_service import (
    evaluate_assignment
)

app = FastAPI(
    title="Student Assignment Evaluation AI",
    version="1.0.0"
)


@app.get("/")
def home():

    return {
        "message": "Student Assignment Evaluation AI Running"
    }


@app.post(
    "/api/v1/evaluate-assignment",
    response_model=AssignmentResponse
)
def evaluate(
    request: AssignmentRequest
):

    result = evaluate_assignment(request)

    return result