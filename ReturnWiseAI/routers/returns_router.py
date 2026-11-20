from fastapi import APIRouter

from models.request_model import ReturnRequest

from models.response_model import ReturnResponse

from services.ai_service import (
    analyze_return_request
)

router = APIRouter(
    prefix="/api/returns",
    tags=["ReturnWise AI"]
)


@router.get("/health")
def health():

    return {
        "status":"running"
    }


@router.post(
    "/analyze",
    response_model=ReturnResponse
)
def analyze_return(
        request:ReturnRequest
):

    return analyze_return_request(
        request
    )