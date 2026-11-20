from fastapi import APIRouter

from models.cricket_model import (
    CricketRequest,
    CricketResponse
)

from services.cricket_service import (
    cricket_answer
)

router = APIRouter(
    prefix="/api/cricket",
    tags=["Cricket Guru AI"]
)


@router.get("/health")
def health():

    return {
        "status": "running"
    }


@router.get("/role")
def role():

    return {
        "role": "Indian Cricket AI Expert",
        "topics": [
            "Indian Cricket",
            "IPL",
            "ICC Events",
            "Batting",
            "Bowling",
            "Fielding",
            "Captaincy",
            "Domestic Cricket",
            "Cricket History"
        ]
    }


@router.post(
    "/ask",
    response_model=CricketResponse
)
def ask_cricket_question(
        request: CricketRequest
):

    return cricket_answer(request)