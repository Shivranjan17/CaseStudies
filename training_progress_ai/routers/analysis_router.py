from fastapi import APIRouter

from models.request_model import (
    LearnerProgressRequest
)

from models.response_model import (
    LearnerProgressResponse
)

from services.ai_service import (
    analyze_progress
)

router = APIRouter(
    prefix="/api/training",
    tags=["Training Progress"]
)


@router.get("/health")
def health():

    return {
        "status": "running"
    }


@router.post(
    "/analyze-progress",
    response_model=LearnerProgressResponse
)
def learner_analysis(
        request: LearnerProgressRequest
):

    return analyze_progress(
        request
    )