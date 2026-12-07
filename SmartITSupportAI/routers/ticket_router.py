from fastapi import APIRouter

from models.request_model import TicketRequest
from services.ai_service import analyze_ticket


router = APIRouter(
    prefix="/api/support",
    tags=["IT Support"]
)


@router.get("/health")
def health():
    return {
        "status": "healthy"
    }


@router.post("/analyze")
def analyze(request: TicketRequest):

    analysis = analyze_ticket(request)

    return {
        "ticket_id": request.ticket_id,
        "employee_name": request.employee_name,
        "analysis": analysis,
        "escalation_required": analysis["priority_level"] in [
            "High",
            "Critical"
        ]
    }